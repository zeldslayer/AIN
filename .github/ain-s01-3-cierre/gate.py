"""S01.3-CIERRE execution gate; no persistence or later cut allowed."""
from pathlib import Path
import hashlib
import importlib.util
import json
import os
import sys
import tempfile

MAIN = '8384da7553d05330968fdac4b0363359edbb6fca'
BASE = '9a907c7a67a1e7bb587181007f77e47262c2c18c'
BRANCH = 'ain-s01/s01-3'
REPO = 'zeldslayer/AIN'
DIR = '.github/ain-s01-3-cierre/'
RESPONSE = 'continuidad/fuentes/AIN-S01-3-CIERRE_RESPUESTA.md'
PROPOSAL = 'continuidad/fuentes/AIN-S01-3-CIERRE_PROPUESTA.md'
PLAN = 'continuidad/planes/AIN-S01-3-CIERRE.json'
CLOSE = 'continuidad/cierres/AIN-S01-3-CIERRE.json'
ADDED = {RESPONSE, PROPOSAL, PLAN, CLOSE, 'especificacion/ux/AIN-S01_3_CIERRE.md',
         } | {DIR+p for p in (
             'gate.py','run_ci.py','test_gate.py','README.md','REGISTRO_REVISION.json','TDD.txt','profile.json','MATRIZ_CA08.json','EVIDENCIA_CI_ENTRADA.json','LOCAL.txt')}
MODIFIED = {'INICIO_SIGUIENTE_CHAT.md','.github/workflows/ain-ci.yml','.github/workflows/ain-s01-3.yml'}

def require(ok, message):
    if not ok:
        raise ValueError(message)

def validate_diff(base, candidate):
    require(set(candidate)==set(base)|ADDED, 'inventario no exacto')
    require({p for p in base if base[p]!=candidate[p]}==MODIFIED, 'ruta protegida alterada')
    require(all(candidate[p][:2]==('100644','blob') for p in ADDED|MODIFIED), 'modo inesperado')

# Population and evidence identities fixed from the audited CA08 cases and remote logs.
CASE_TESTS = {'T08-01': ('test_s01_variant.VariantContractTests.test_explicit_independent_descriptor', 'test_s01_variant.VariantContractTests.test_collection_requires_explicit_revision_and_immutable_descriptors', 'test_s01_nsw.NSWContractTests.test_same_design_distinct_contexts_without_identity_or_classification_changes'), 'T08-02': ('test_s01_variant.VariantContractTests.test_road_only_declared_levels',), 'T08-03': ('test_s01_variant.VariantContractTests.test_auxiliary_unknown_and_explicit_levels_no_inference', 'test_s01_variant.VariantContractTests.test_auxiliary_cannot_declare_two_distinct_known_levels', 'test_s01_variant.VariantContractTests.test_no_reclassification_or_payload_changes', 'test_s01_nsw.NSWContractTests.test_nonroad_does_not_claim_road_width_class'), 'T08-04': ('test_s01_nsw.VariantStateTests.test_all_sixteen_independent_state_pairs', 'test_s01_nsw.VariantStateTests.test_pending_without_candidate_and_reject_malformed_literals', 'test_s01_variant.VariantContractTests.test_descriptor_rejects_implicit_or_untyped_inputs', 'test_s01_nsw.NSWContractTests.test_only_nsw_literals_or_unresolved_explicit_datum', 'test_s01_nsw.NSWContractTests.test_applicability_and_datum_are_distinct_and_consistent'), 'T08-05': ('test_s01_nsw.NSWContractTests.test_same_design_distinct_contexts_without_identity_or_classification_changes', 'test_s01_nsw.NSWContractTests.test_context_and_revision_must_be_explicit', 'test_s01_nsw.NSWContractTests.test_only_nsw_literals_or_unresolved_explicit_datum', 'test_s01_nsw.NSWContractTests.test_applicability_and_datum_are_distinct_and_consistent', 'test_s01_nsw.NSWContractTests.test_nonroad_does_not_claim_road_width_class'), 'T08-06': ('test_s01_variant.VariantContractTests.test_no_reclassification_or_payload_changes', 'test_s01_nsw.NSWContractTests.test_same_design_distinct_contexts_without_identity_or_classification_changes', 'test_s01_persistence.PersistenceTests.test_legacy_writer_omissions_preserve_independent_classification', 'test_s01_persistence.PersistenceTests.test_observed_donors_are_separate_from_proposed_classification'), 'T08-07': ('test_s01_persistence.PersistenceTests.test_historical_absence_and_noop_preserve_bytes', 'test_s01_persistence.PersistenceTests.test_copy_of_historical_draft_does_not_materialize_absent_fields', 'test_s01_persistence.PersistenceTests.test_rollback_preserves_prior_revision_with_extended_payload', 'test_catalog.CatalogTests.test_identity_history_and_retirement')}
ENTRY_JOBS = {161866168134: (52335798482, 'ubuntu-latest', 'push', 'ec7edda947c853e1f168f467a0ef88494d3f671848744421977f94bec5dbb9c0'), 161866168868: (52335798482, 'windows-latest', 'push', '4888ec30236cd57383e906f68f10196ec5f551a20321f63a9828ac1d844a65f6'), 161866200883: (52335808510, 'ubuntu-latest', 'pull_request', '9133a68df087543efc355081884fdcef811ddfd81df0405c66aea8b0c1cec10a'), 161866201252: (52335808510, 'windows-latest', 'pull_request', '9df3eea4bdc41b7efcfffe024ffc9bd9b0faf728bc0a2f82a20c3d35b0f37846')}
ENTRY_MARKS = ('PASS: PQA S01.3.4 entrada', 'PASS: PQA S01.3.4 salida', 'PASS: C01 — 70 lotes, 356 registros, 0 pendientes; DO 115/115 (85 explícitos, 30 contextuales)', 'PASS: 78 identidades históricas + 7 CA08 S01.3.4', 'Ran 85 tests', 'Ran 12 tests', 'PASS: secuencia CI S01.3.4 integral')

def validate_audit(matrix, evidence):
    require(matrix['base_commit']==BASE and matrix['criterio']=='S01-CA08'
            and matrix['alcance']=='dominio DP01–DP03, DP02 A', 'alcance CA08 alterado')
    rows=matrix['casos']
    require([row['id'] for row in rows]==list(CASE_TESTS), 'población T08 incorrecta')
    for row in rows:
        require(row['resultado']=='PASS' and tuple(row['pruebas'])==CASE_TESTS[row['id']]
                and all(isinstance(row[k],str) and row[k].strip() for k in ('obligacion','autoridad','limite')),
                'cotejo T08 incompleto')
    tests={t for names in CASE_TESTS.values() for t in names}
    require(evidence['base_commit']==BASE and evidence['base_tree']=='6ad6b42075914933f0c022351cda2ab3d4dceea6',
            'evidencia CI de otra base')
    require([job['job_id'] for job in evidence['jobs']]==list(ENTRY_JOBS),'jobs históricos incompletos')
    for job in evidence['jobs']:
        require((job['run_id'],job['os'],job['event'],job['sha256_log_utf8'])==ENTRY_JOBS[job['job_id']]
                and job['conclusion']=='success','job histórico inválido')
        require(set(job['pruebas'])==tests and all(f'({t}) ... ok' in line for t,line in job['pruebas'].items()),
                'evidencia de prueba incompleta')
        require(set(job['marcadores'])==set(ENTRY_MARKS) and all(m in line for m,line in job['marcadores'].items()),
                'marcadores históricos incompletos')

def validate_event(event, ref, repo, head, main, event_sha, payload):
    require(repo==REPO and main==MAIN and bool(head), 'repo o main incorrectos')
    if event=='push':
        require(ref=='refs/heads/'+BRANCH and event_sha==head, 'push no autorizado')
    elif event=='pull_request':
        pr=payload['pull_request']
        require(pr['head']['repo']['full_name']==REPO and pr['head']['ref']==BRANCH
                and pr['head']['sha']==head and pr['base']['repo']['full_name']==REPO
                and pr['base']['ref']=='main' and pr['base']['sha']==MAIN, 'PR no autorizado')
    else:
        raise ValueError('evento no autorizado')

def validate_authorization(data):
    require(hashlib.sha256(data).hexdigest()=='faed6bcde38524ea44def0734669d7cc83ae44147b4c8deba7c60632571f1a7c', 'ratificación alterada')

def validate_workflows(pr_workflow, push_workflow):
    require(hashlib.sha256(pr_workflow).hexdigest() ==
            '270d31f373013bf8cb5fbbcda5357e171075f7ccf4d50956331a95470f564f57'
            and hashlib.sha256(push_workflow).hexdigest() ==
            '727820f8c799f566b7474e0d5dd38e26bd84ed450c9684a530923bb865f9fc80',
            'enrutamiento aprobado alterado')

def validate_population(s, mode):
    expected={'entrada':'70 lotes, 356 registros, 0 pendientes','salida':'71 lotes, 357 registros, 0 pendientes'}[mode]
    require('PASS: C01 — '+expected+'; DO 115/115 (85 explícitos, 30 contextuales)' in s.splitlines(), 'población C01 incorrecta')

def load_old():
    path=Path(__file__).resolve().parent.parent/'ain-s01-2-f03'/'gate.py'
    spec=importlib.util.spec_from_file_location('historic_f03',path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def main(mode):
    old=load_old()
    root=Path(__file__).resolve().parents[2]
    git,inventory,scan=old.git,old.inventory,old.scan
    head=git(root,'rev-parse','HEAD').decode().strip()
    main_sha=git(root,'rev-parse','refs/remotes/origin/main').decode().strip()
    event=os.environ.get('GITHUB_EVENT_NAME')
    payload=json.loads(Path(os.environ['GITHUB_EVENT_PATH']).read_text(encoding='utf-8')) if event=='pull_request' else {}
    validate_event(event,os.environ.get('GITHUB_REF'),os.environ.get('GITHUB_REPOSITORY'),head,main_sha,os.environ.get('GITHUB_SHA'),payload)
    git(root,'merge-base','--is-ancestor',MAIN,BASE)
    git(root,'merge-base','--is-ancestor',BASE,'HEAD')
    require(git(root,'rev-parse',BASE+'^{tree}').decode().strip()=='6ad6b42075914933f0c022351cda2ab3d4dceea6','árbol base distinto')
    before,current=inventory(root,BASE),inventory(root,'HEAD')
    validate_diff(before,current)
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        data=scan(root,'HEAD',current,tmp)
        validate_authorization(data[RESPONSE])
        validate_workflows(data[".github/workflows/ain-ci.yml"],data[".github/workflows/ain-s01-3.yml"])
        require(data['INICIO_SIGUIENTE_CHAT.md'].endswith(git(root,'show',BASE+':INICIO_SIGUIENTE_CHAT.md')),
                'histórico de continuidad reescrito')
        validate_audit(json.loads(data[DIR+'MATRIZ_CA08.json']),json.loads(data[DIR+'EVIDENCIA_CI_ENTRADA.json']))
        expected={'version':'AIN-S01-GIT-V3-EXEC-S01.3-CIERRE','base_commit':BASE,'main_commit':MAIN,
                  'adiciones':sorted(ADDED),'modificaciones':sorted(MODIFIED),
                  'sha256_overlay':{p:old.sha(data[p]) for p in sorted((ADDED|MODIFIED)-{DIR+'profile.json'})}}
        require(json.loads(data[DIR+'profile.json'])==expected,'perfil o huellas incorrectos')
        record=json.loads(data[DIR+'REGISTRO_REVISION.json'])
        require(record['base_commit']==BASE and set(record['cambios'])==ADDED|MODIFIED,'registro incompleto')
        for p,item in record['cambios'].items():
            require(item['accion']==('modificado' if p in MODIFIED else 'nuevo') and item['justificacion'].strip(),'registro sin justificación')
        for axis in ('revision_estandares','revision_especificacion'):
            require(record[axis]['estado']=='PASS' and record[axis]['evidencia'].strip() and not record[axis]['hallazgos_materiales_abiertos'],'revisión abierta')
        import io
        from contextlib import redirect_stdout
        capture=io.StringIO()
        with redirect_stdout(capture):
            if mode=='entrada':
                old.c01(scan(root,BASE,before,tmp),tmp,'70 lotes, 356 registros, 0 pendientes')
            else:
                old.c01(data,tmp,'71 lotes, 357 registros, 0 pendientes')
        print(capture.getvalue(),end='',flush=True)
        validate_population(capture.getvalue(),mode)
    print('PASS: PQA S01.3-CIERRE '+mode+'; persistencia, históricos y fases posteriores protegidos',flush=True)

if __name__=='__main__':
    if len(sys.argv)!=2 or sys.argv[1] not in ('entrada','salida'):
        raise SystemExit('modo inválido')
    main(sys.argv[1])
