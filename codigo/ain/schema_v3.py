"""PF01–PF05: additive physical dictionary schema, no imported content."""

# Explicit NULL checks matter: SQLite CHECK accepts UNKNOWN.
def states(column, values):
    return f"CHECK ({column} IN ({','.join(repr(v) for v in values.split())}))"

def hash_check(column):
    return f"CHECK (length({column})=64 AND {column} NOT GLOB '*[^0-9a-f]*')"

def occurrence_fk(prefix=""):
    return f"FOREIGN KEY ({prefix}source_id,{prefix}member_no,{prefix}record_no,{prefix}ordinal) REFERENCES dict_occurrence(source_id,member_no,record_no,ordinal)"

def source_fk(prefix=""):
    return f"FOREIGN KEY (rev,{prefix}source_id) REFERENCES dict_revision_source(rev,source_id)"

def tuple_state(prefix):
    cols = [prefix + n for n in ("source_id", "member_no", "record_no", "ordinal")]
    return (" AND ".join(c+" IS NULL" for c in cols), " AND ".join(c+" IS NOT NULL" for c in cols))

disc_null, disc_full = tuple_state("disc_")
to_null, to_full = tuple_state("to_")
axes = ("ai", "family", "elevation")
context_fields = ",".join(f"{a}_state TEXT NOT NULL,{a}_literal TEXT NOT NULL" for a in axes)
context_checks = ",".join(
    f"CHECK (({a}_state='known' AND {a}_literal<>'') OR "
    f"({a}_state IN ('unknown','absent','not_applicable') AND {a}_literal=''))"
    for a in axes)
context_key = ",".join(f"{a}_state,{a}_literal" for a in axes)

_DDL = (
    """CREATE TABLE dict_revision(
        rev INTEGER NOT NULL PRIMARY KEY CHECK(rev>0),
        parent_rev INTEGER REFERENCES dict_revision(rev),
        created_utc TEXT NOT NULL, reason TEXT NOT NULL,
        CHECK ((rev=1 AND parent_rev IS NULL) OR
               (rev>1 AND parent_rev IS NOT NULL AND parent_rev=rev-1)))""",
    f"""CREATE TABLE dict_source(
        source_id TEXT NOT NULL PRIMARY KEY,
        content_sha256 TEXT NOT NULL {hash_check('content_sha256')},
        provenance_sha256 TEXT NOT NULL {hash_check('provenance_sha256')},
        source_kind TEXT NOT NULL {states('source_kind','property_document donor_export tool_evidence other_document')},
        format TEXT NOT NULL {states('format','text csv tsv json zip')},
        provenance_json TEXT NOT NULL, raw_bytes BLOB NOT NULL CHECK(typeof(raw_bytes)='blob'),
        UNIQUE(content_sha256,provenance_sha256))""",
    f"""CREATE TABLE dict_member(
        source_id TEXT NOT NULL REFERENCES dict_source(source_id),
        member_no INTEGER NOT NULL CHECK(member_no>0),
        member_name TEXT NOT NULL, member_sha256 TEXT NOT NULL {hash_check('member_sha256')},
        PRIMARY KEY(source_id,member_no))""",
    """CREATE TABLE dict_occurrence(
        source_id TEXT NOT NULL, member_no INTEGER NOT NULL,
        record_no INTEGER NOT NULL CHECK(record_no>0), ordinal INTEGER NOT NULL CHECK(ordinal>=0),
        parent_ordinal INTEGER, kind TEXT NOT NULL, entity_literal TEXT,
        literal TEXT, raw_text TEXT NOT NULL,
        PRIMARY KEY(source_id,member_no,record_no,ordinal),
        FOREIGN KEY(source_id,member_no) REFERENCES dict_member(source_id,member_no),
        FOREIGN KEY(source_id,member_no,record_no,parent_ordinal)
            REFERENCES dict_occurrence(source_id,member_no,record_no,ordinal),
        CHECK ((ordinal=0 AND parent_ordinal IS NULL AND kind IN
                ('property','flag_description','heading','blank','donor_row','donor_header','other'))
            OR (ordinal>0 AND parent_ordinal IS NOT NULL AND parent_ordinal=0
                AND kind IN ('option','donor_field'))))""",
    """CREATE TABLE dict_revision_source(
        rev INTEGER NOT NULL REFERENCES dict_revision(rev),
        source_id TEXT NOT NULL REFERENCES dict_source(source_id),
        PRIMARY KEY(rev,source_id))""",
    f"""CREATE TABLE dict_definition(
        property_id TEXT NOT NULL PRIMARY KEY,
        entity TEXT NOT NULL {states('entity','Road Lane LaneProp Segment Node')},
        native_literal TEXT NOT NULL, discriminator_kind TEXT NOT NULL, discriminator TEXT NOT NULL,
        disc_source_id TEXT, disc_member_no INTEGER, disc_record_no INTEGER, disc_ordinal INTEGER,
        UNIQUE(entity,native_literal,discriminator_kind,discriminator),
        {occurrence_fk('disc_')},
        CHECK ((discriminator_kind='none' AND discriminator='' AND {disc_null})
            OR (discriminator_kind='accredited' AND discriminator<>'' AND {disc_full})))""",
    """CREATE TABLE dict_definition_revision(
        rev INTEGER NOT NULL REFERENCES dict_revision(rev),
        property_id TEXT NOT NULL REFERENCES dict_definition(property_id),
        lifecycle TEXT NOT NULL, native_description TEXT, translation TEXT, interpretation TEXT,
        declared_type TEXT, note TEXT, superseded_by_property_id TEXT,
        PRIMARY KEY(rev,property_id),
        FOREIGN KEY(rev,superseded_by_property_id) REFERENCES dict_definition_revision(rev,property_id),
        CHECK ((lifecycle='active' AND superseded_by_property_id IS NULL)
            OR (lifecycle='withdrawn' AND note IS NOT NULL AND note<>''
                AND (superseded_by_property_id IS NULL OR superseded_by_property_id<>property_id))))""",
    f"""CREATE TABLE dict_occurrence_binding(
        rev INTEGER NOT NULL, source_id TEXT NOT NULL, member_no INTEGER NOT NULL,
        record_no INTEGER NOT NULL, ordinal INTEGER NOT NULL, property_id TEXT,
        binding_state TEXT NOT NULL, reason TEXT NOT NULL,
        PRIMARY KEY(rev,source_id,member_no,record_no,ordinal),
        {source_fk()}, {occurrence_fk()},
        FOREIGN KEY(rev,property_id) REFERENCES dict_definition_revision(rev,property_id),
        CHECK ((binding_state='linked' AND property_id IS NOT NULL)
            OR binding_state='candidate'
            OR (binding_state IN ('ambiguous','unmatched','not_applicable') AND property_id IS NULL)))""",
    f"""CREATE TABLE dict_context(
        context_id INTEGER NOT NULL PRIMARY KEY,
        {context_fields}, UNIQUE({context_key}), {context_checks})""",
    f"""CREATE TABLE dict_claim(
        rev INTEGER NOT NULL, claim_no INTEGER NOT NULL CHECK(claim_no>0),
        property_id TEXT NOT NULL, context_id INTEGER NOT NULL REFERENCES dict_context(context_id),
        role TEXT NOT NULL {states('role','definition donor_original adaptation')},
        availability TEXT NOT NULL {states('availability','present field_absent unknown')},
        applicability TEXT NOT NULL {states('applicability','applicable not_applicable unknown pending')},
        value_state TEXT NOT NULL, value_type TEXT, value_text TEXT, native_unit TEXT,
        verification TEXT NOT NULL {states('verification','observed verified hypothesis unknown pending')},
        effect_state TEXT NOT NULL {states('effect_state','observed_effect no_effect_observed unknown not_applicable pending')},
        effect_text TEXT, observation TEXT, reason TEXT NOT NULL,
        metric_state TEXT NOT NULL, metric_unit TEXT, metric_text TEXT, factor_num TEXT, factor_den TEXT,
        PRIMARY KEY(rev,claim_no),
        FOREIGN KEY(rev,property_id) REFERENCES dict_definition_revision(rev,property_id),
        CHECK ((value_state='known' AND value_type IS NOT NULL AND value_text IS NOT NULL
                AND value_type IN ('bool','int','decimal','text')
                AND (value_type<>'bool' OR value_text IN ('true','false')))
            OR (value_state IN ('native_none','absent','unknown','not_applicable','pending')
                AND value_type IS NULL AND value_text IS NULL)),
        CHECK ((metric_state='converted' AND value_state='known' AND value_type IN ('int','decimal')
                AND native_unit IS NOT NULL AND native_unit<>'' AND metric_unit IS NOT NULL AND metric_unit<>''
                AND metric_text IS NOT NULL AND metric_text<>'' AND factor_num IS NOT NULL AND factor_num<>''
                AND factor_den IS NOT NULL AND factor_den<>'')
            OR (metric_state IN ('unknown','not_applicable','pending') AND metric_unit IS NULL
                AND metric_text IS NULL AND factor_num IS NULL AND factor_den IS NULL)))""",
    f"""CREATE TABLE dict_claim_evidence(
        rev INTEGER NOT NULL, claim_no INTEGER NOT NULL, evidence_no INTEGER NOT NULL CHECK(evidence_no>0),
        purpose TEXT NOT NULL {states('purpose','original identity context observation verification conversion donor adaptation')},
        source_id TEXT NOT NULL, member_no INTEGER NOT NULL, record_no INTEGER NOT NULL, ordinal INTEGER NOT NULL, note TEXT,
        PRIMARY KEY(rev,claim_no,evidence_no),
        FOREIGN KEY(rev,claim_no) REFERENCES dict_claim(rev,claim_no),
        {source_fk()}, {occurrence_fk()})""",
    f"""CREATE TABLE dict_donor_edge(
        rev INTEGER NOT NULL, edge_no INTEGER NOT NULL CHECK(edge_no>0),
        from_source_id TEXT NOT NULL, from_member_no INTEGER NOT NULL, from_record_no INTEGER NOT NULL, from_ordinal INTEGER NOT NULL,
        to_source_id TEXT, to_member_no INTEGER, to_record_no INTEGER, to_ordinal INTEGER,
        relation_literal TEXT NOT NULL, raw_reference TEXT NOT NULL, relation_state TEXT NOT NULL,
        evidence_source_id TEXT NOT NULL, evidence_member_no INTEGER NOT NULL, evidence_record_no INTEGER NOT NULL, evidence_ordinal INTEGER NOT NULL,
        PRIMARY KEY(rev,edge_no),
        {occurrence_fk('from_')}, {occurrence_fk('to_')}, {occurrence_fk('evidence_')},
        {source_fk('from_')}, {source_fk('to_')}, {source_fk('evidence_')},
        CHECK ((relation_state='unresolved' AND {to_null}) OR (relation_state='linked' AND {to_full})))""",
    "CREATE INDEX dict_binding_property ON dict_occurrence_binding(rev,property_id)",
    "CREATE INDEX dict_claim_context ON dict_claim(rev,property_id,context_id)",
    "CREATE INDEX dict_evidence_occurrence ON dict_claim_evidence(source_id,member_no,record_no,ordinal)",
    "CREATE INDEX dict_edge_from ON dict_donor_edge(rev,from_source_id,from_member_no,from_record_no,from_ordinal)",
    "CREATE INDEX dict_edge_to ON dict_donor_edge(rev,to_source_id,to_member_no,to_record_no,to_ordinal)",
)

# STRICT enforces declared storage classes, including integer ordinals.
DICTIONARY_SCHEMA = tuple(
    sql + (" STRICT, WITHOUT ROWID" if sql.startswith(("CREATE TABLE dict_revision(", "CREATE TABLE dict_context("))
           else " STRICT") if sql.startswith("CREATE TABLE") else sql
    for sql in _DDL
)
