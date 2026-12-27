PRAGMA foreign_keys=ON;
CREATE TABLE divisions(name TEXT PRIMARY KEY);
INSERT INTO divisions VALUES ('Roads'),('Auxiliary Networks'),('Props'),('Decals');
CREATE TABLE assets(id INTEGER PRIMARY KEY AUTOINCREMENT, division TEXT NOT NULL REFERENCES divisions(name), retired INTEGER NOT NULL DEFAULT 0 CHECK(retired IN (0,1)));
CREATE TABLE revisions(asset_id INTEGER NOT NULL REFERENCES assets(id), revision INTEGER NOT NULL CHECK(revision>0), payload TEXT NOT NULL, production_state TEXT NOT NULL DEFAULT 'Propuesto', PRIMARY KEY(asset_id,revision));
CREATE TABLE publication_refs(asset_id INTEGER NOT NULL, revision INTEGER NOT NULL, reference TEXT NOT NULL, PRIMARY KEY(asset_id,revision,reference), FOREIGN KEY(asset_id,revision) REFERENCES revisions(asset_id,revision));
INSERT INTO assets(division) VALUES ('Roads');
PRAGMA user_version=1;
