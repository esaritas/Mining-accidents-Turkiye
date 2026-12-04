-- 007_commodity_classification_system.sql
-- Admit 'project_commodity' to incident_classifications.
--
-- What a mine produced, as the source states it for an accident record
-- ("taş kömürü ocağında", "krom madeninde", "mermer ocağında"). It is coded
-- against the same commodity vocabulary the sites use, so an accident and a
-- site can be read on one map. A classification rather than a new incident
-- column, because it carries its own claim and assertion status like every
-- other project classification, and most records will never have one.
--
-- SQLite cannot widen a CHECK in place, so the table is rebuilt exactly as in
-- migration 004: no immutability trigger on this table, primary keys copied
-- intact, so every source_claim_id reference still resolves.

PRAGMA foreign_keys = OFF;

CREATE TABLE incident_classifications_new (
    classification_id INTEGER PRIMARY KEY,
    incident_id INTEGER NOT NULL REFERENCES incidents (incident_id),
    classification_system TEXT NOT NULL CHECK (classification_system IN
        ('project_hazard', 'project_event_mechanism', 'project_mode_of_harm',
         'project_contributing_condition', 'project_environmental_mechanism',
         'project_commodity', 'ESAW', 'ICSE', 'NACE', 'other')),
    classification_level TEXT,
    classification_code TEXT NOT NULL,       -- project_* codes validated against vocabularies
    classification_label_tr TEXT,
    classification_label_en TEXT,
    assertion_status TEXT NOT NULL DEFAULT 'unknown' CHECK (assertion_status IN
        ('reported', 'alleged', 'preliminary_finding', 'technical_finding',
         'official_finding', 'judicial_finding', 'disputed', 'withdrawn', 'unknown')),
    source_claim_id INTEGER REFERENCES claims (claim_id),
    review_status TEXT NOT NULL DEFAULT 'pending' CHECK (review_status IN
        ('pending', 'needs_review', 'reviewed')),
    notes TEXT,
    created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

INSERT INTO incident_classifications_new
SELECT classification_id, incident_id, classification_system, classification_level,
       classification_code, classification_label_tr, classification_label_en,
       assertion_status, source_claim_id, review_status, notes, created_at, updated_at
  FROM incident_classifications;

DROP TRIGGER trg_incident_classifications_updated_at;
DROP TABLE incident_classifications;
ALTER TABLE incident_classifications_new RENAME TO incident_classifications;

CREATE TRIGGER trg_incident_classifications_updated_at
AFTER UPDATE ON incident_classifications
BEGIN
    UPDATE incident_classifications SET updated_at = strftime('%Y-%m-%dT%H:%M:%SZ', 'now')
    WHERE classification_id = NEW.classification_id;
END;

PRAGMA foreign_keys = ON;
