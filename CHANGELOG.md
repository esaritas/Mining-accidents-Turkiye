# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow
semantic versioning once the project reaches a first release.

## [Unreleased]

### Map bubbles that open into mines and companies (2026-12-04, third change)

- **In "Mines and companies", each province is one red bubble** with its
  number of accident records. Clicking it opens a ring around it: one named,
  numbered mark per mine the sources name, per company named where the mine is
  not identified, and one for records naming neither. The other bubbles fade
  while one is open; the centre, empty map or Escape closes it. A row in the
  list beside the map opens its bubble. Works by keyboard and touch.

### Accidents by mine and company (2026-12-04, second change)

- **"Mines and companies" replaces "By type of mining" on the map.** In each
  province every accident record sits in exactly one numbered mark: the mine
  the sources name (diamond), else the company they name (square), else
  neither (circle). Colour is still the type of mining. A list beside the map
  gives each mine with its company and each company with its records, by name.
- **12 accidents tied to 8 documented mines** (Armutçuk 2, Kozlu 4, Karadon,
  Amasra 2022, Çöllolar, Çöpler, Sorgun, Eynez for Soma 2014), each through a
  quote that names the mine and a recorded decision
  (`scripts/evidence_2026_12_04_mine_links.py`). Where a place holds several
  mines, no link is made. Rule: open question 50, PROPOSED.
- **`incidents.facility_id` is now a decided field**, exported as
  `mine_site_ref` in `incidents.csv` with a foreign key to `facilities.csv`.
  The record panel has a "Mine" row, and the link's quote is in its evidence.

### Accidents by type of mining (2026-12-04)

- **"By type of mining" replaces "Location precision" on the map.** Each
  province shows one numbered mark per type of mine (coal and lignite, metal
  ore, industrial mineral, type not stated), so several accidents at different
  kinds of mine in one province are visible. The tooltip lists the records.
  Provinces stay plain and site marks are faded in this view.
- **Type of mine from the sources, 45 of 70 records.** Each one rests on a
  quote checked word for word (the list article, the Chamber of Mining
  Engineers' 2010-2020 report, three archived articles and two statements on
  file). Nothing is inferred from the kind of event; 25 records stay "type not
  stated". Classification system `project_commodity` (migration 007),
  commodity vocabulary 1.2 (`coal_unspecified`, `feldspar`, `magnesite`). The
  coding rule is open question 49, PROPOSED.
- **The record panel** has a "Type of mining" row.
- **Possible duplicate flagged, not removed:** TR-MINE-2014-0003 repeats the
  list entry of TR-MINE-1983-0003, and its date is the citation's access
  date. A dated notice is on the record until a reviewer decides.

### Quieter map (2026-12-03)

- **Provinces are shaded by the number of published records** the filters
  leave in them (classes 1, 2, 3-4, 5-9, 10+), in place of the death circles.
  Deaths stay in the side panel and the tooltips. The caption says that a
  darker shade means more records in this register, not a more dangerous
  province.
- **Site marks are one small diamond per province** with a white outline, so
  they read on every shade; how many sites a province holds is in the tooltip.
  Environmental triangles no longer sit on top of a site mark.
- **Fewer labels:** only the selected province and those with three or more
  records are named. "Location precision" adds a dot for each record with
  facility-level coordinates.
- **The period maps use the same shading.** Decision recorded as implementation
  note I in `docs/open_questions.md`.

### Natural Turkish and plainer English (2026-12-03, second pass)

- **Turkish rewritten for natural usage, not word for word.** "Register" is now
  "veritabanı", so "kayıt" only ever means one record. "Snapshot" is "sürüm"
  (Turkish "kesit veri" means cross-sectional data). "Tek ölümlü kazalar"
  replaces "tekil ölümler"; "kaynağı belirtilmiş" replaces "kaynaklı", which
  reads as "caused by". A Wikipedia entry is a "madde", public domain is "kamu
  malı", a checksum is a "sağlama toplamı", the skip link reads "Ana içeriğe
  geç". Company roles say "madeni işleten" instead of "ocağı yürüten". Commands
  use one polite form throughout.
- **Mechanism vocabulary 1.2:** heyelan/şev kayması, aracın kontrolden çıkması,
  elektrik kazası, patlatma kazası. Stored classification labels updated and
  logged; codes unchanged.
- **The five notice texts** reworded in Turkish; one source label now uses the
  page's own title ("TTK · Tarihçe, 1983").
- **English:** formulaic phrasing removed (stacked "not X, not Y" endings, "by
  design", "carries no standing", slogan-style fragments, a three-part heading),
  and the personal-data statement now appears once instead of twice.

### Proofreading, Turkish and English (2026-12-03)

- **Page text proofread in both languages** (`dashboard/strings.js`). Turkish:
  one name for each button and section, "dâhil", "sütun", "il düzeyinde", a
  wrong suffix after a percentage, "ihtilaflı" for a disputed toll, typographic
  apostrophes. English: one spelling convention, singular and plural forms
  that agree with the number, plainer wording in several notes.
- **No raw field names or English words on the Turkish page.** The record panel
  names every field in the page language; country names follow the language;
  the footer gives the month in words; the browser tab title is translated.
- **Seven record titles aligned** across the two languages and with the rest of
  the register, each through a recorded `manual_override` decision
  (`scripts/proofread_titles_2026_12_03.py`). No fact about any event changed.
- **Labels:** Turkish labels in the mechanism vocabulary corrected (version 1.1),
  milestone labels in `policy_events.csv` made consistent, two notice texts
  reworded, and a short column label added for "falling object".

### Sources, page files, corrections module (2026-11-17)

- **Nine more tolls cite the Chamber of Mining Engineers** through its journal
  (Bilimsel Madencilik Dergisi, June 2015, Çizelge 1). Deaths resting on
  Wikipedia or the press: 102 of 1,125, from 206. Every quote checked verbatim
  (`scripts/evidence_2026_11_17.py`).
- **Two disputes put on the record, not settled.** Sorgun 1995: 38 kept, now
  cited to a local report that gives the breakdown; the journal's 37 is on file
  and the toll is marked disputed. Aşkale 2003: the journal's 8 is on file
  beside the published 7. Both carry a dated note on the page.
- **Injuries:** Kozlu 1992 (77 injured rescued) and Dursunbey 2010 (20). 8 of
  70 records now carry an injury figure.
- **The page file is split** into `index.html` (markup), `styles.css`,
  `strings.js` and `app.js`. The build inlines them, so the published page is
  still one self-contained file. Tests read the assembled page.
- **`corrections.py` is split** into the programme, `corrections_data.py`
  (the audit's tables), `correction_tools.py` (shared building blocks) and
  `corrections_review2.py`. Every definition moved unchanged, which was checked
  against the original source; the old names still import from `corrections`.

### Recovery, evidence and presentation (2026-11-16)

The working database was lost on 2026-11-11 with the container that held it.
This entry covers its recovery and the work the quality audit of that date
called for (`docs/qc_audit_2026_11_11.md`, with its follow-up section).

- **The database is back and has a committed copy.** `restore.py` rebuilds it
  from the public export; exporting the rebuilt database reproduced all 14
  published files byte for byte. `ledger.py` writes every table to
  `data/ledger/` with each export and rebuilds the database from it. CI proves
  the round trip on every push. `make restore` on a fresh checkout gives a
  working database. See `docs/database_recovery.md`.
- **Sources are stronger.** Eleven death tolls now cite TTK's chronology or the
  Chamber of Mining Engineers in place of a tertiary source stating the same
  figure. Deaths resting on Wikipedia or the press: 206 of 1,125, from 768 of
  1,092. 63 of 70 toll citations carry the supporting passage, from 8 of 52.
  The 26 Wikipedia and Wikidata revisions behind the citations are archived
  with permanent links.
- **Disagreements settled.** Dursunbey 2010: 13 on the day, 17 in the chamber's
  later report, a revised toll. Yeni Çeltek 1990: 68. Amasra 2014: 2. Soma
  2026: two injured, reported collapse. Afşin-Elbistan 2011: two slope failures
  on 6 and 10 February. Left open with the reason stated: the Kozlu 1983 date,
  Sorgun 1995.
- **18 records added**, 70 in all, 1,125 deaths. Nine from the chamber's
  2010-2020 accident report, nine for February, April and May 2021 from the
  list article. 2012, 2017, 2020 and 2021 are no longer empty.
- **Decisions in this pass were delegated** by the owner to an AI assistant and
  are marked as such on each decision and counted on the page (open question
  44).
- **The page states the 2010 break.** One period scheme; the change from
  multi-death events only to single deaths too is marked on the maps and the
  chart; a second series keeps only events of three or more deaths.
- **Removed:** the rates panel (third-hand figures side by side), the "toll
  status unrecorded" label, the always-empty Status column of the sites table.
- **Fixed on the page:** Zonguldak and Manisa unlabelled on the map; truncated
  chart annotations; overprinted axis labels; the chart opening on 1983 on a
  phone; phone tables showing two columns (rows are now cards); 22 screens on a
  phone (now 13); the province table ordered by deaths (now alphabetical);
  links, small text and target sizes; a skip link and table captions.
- **Monitoring:** each source swept on its own, connection errors retried, a
  report always written, an issue on failure, the review session after the
  sweep and with the repository. The November sweep was run: nothing waiting.
- **Tests:** 221, from 186. The modules that make and correct decisions are
  now tested; coverage 74%, from 66%.
- **Privacy:** a parliamentary citation that named the member who spoke now
  reads without the name.

### Changed: map and narrative redesign (2026-09-05, owner request)
- **The published map now works on a phone.** Its only listeners were
  `mousemove`/`mouseleave`, so tapping did nothing and the map carried no
  detail at all for touch users; there was also no keyboard or screen-reader
  access. Features are now reachable by pointer, tap, and keyboard (Enter or
  Space, Escape to dismiss), carry `<title>` names and `tabindex`, and have
  70px hit targets (WCAG 2.5.8 asks for 24px).
- **Equal-area projection.** Province geometry is projected in the browser with
  an Albers Equal Area Conic fitted to Türkiye (standard parallels 37.5N/41.5N),
  replacing an equirectangular projection that sheared the country north to
  south. Measured on equal-area test quads: 0% error, against 7.3% before.
  Colouring areas requires an equal-area projection.
- **Counts are carried by proportional marks, not by province colour.** Shading
  absolute counts on an area-varying base let large provinces look worse for
  being large, and no exposure denominator exists in the repository to normalize
  it (open questions #6, #18). The choropleth remains as a secondary "Shaded
  provinces" view, with breaks re-cut to the real distribution (1/5/20/50/300+);
  the old 100-299 class was empty and 427 and 304 shared a shade.
- **All 51 records are now on the map**, not 5. Records whose sources publish no
  coordinates appear as hollow marks on a computed interior point of their
  province, never as pins, labelled "province-level; exact site not published"
  (implementation note G). Mark area scales with the count against a fixed
  reference maximum, and a size legend was added; the old scale capped at ~49
  deaths, so Soma (301) looked identical to a 49-fatality event.
- **Co-located sites cluster** with a count instead of being nudged apart; the
  old nudge displaced marks about 17 km east with no visual cue.
- **Linked and shareable.** Selecting a province filters the whole page, and the
  filter state is reflected in the URL, so a view can be shared or bookmarked.
- **Era small multiples** show where loss sat in each era and filter the page to
  those years. Filtered counts only, no new metric.
- **Record detail panel** with every citation and assertion status, opened from
  a row or a mark; both tables are now sortable with `aria-sort`.
- **The story costs half what it did**: five chapters instead of eight, ~3.5
  viewport heights instead of ~6.9. Long captions collapse on small screens.
- **Leaflet removed.** The artifact never emitted the vendor tags, so the tile
  map was dead code on the published site while disagreeing with the SVG
  renderer on marker anchor, size law and cap. One renderer now.
- `build-artifact` falls back to the committed `dashboard/data.js` when no
  populated database is present, so the artifact is rebuildable from a clean
  clone. First tests for the artifact template contract (four regexes that
  nothing covered) and for `I18N` en/tr key parity.

### Changed: senior-analyst review response, P0 + schema (2026-07-25)
- Corrected the 2019 Soma/Manisa record against our own stored source: the
  bullet reads "13 Ocak" with "1 işçi yaralandı", so the event date is now
  13 January 2019 (was a mis-parsed 3 February) and injuries is 1 (was blank).
  Applied as superseding claim_decisions, so the prior claim is preserved.
- Marked the 2003 Aşkale/Erzurum toll (7) as disputed, since sources report
  7, 8 or 9; the stated value is retained pending an authoritative source.
- Reframed the İSİG "coverage gap" everywhere (tiles, chart, story, legend,
  tooltip, and the payload caveat) from "counted, never publicly recorded" to
  "counted by İSİG but not represented in this register" (EN+TR). İSİG is
  itself a public record, so the old wording was a logical overclaim.
- Renamed "Active sites" to "Documented sites"; the map heading no longer says
  "where mining happens"; "passed the full review threshold" is now "met the
  project's current publication rules"; the international panel is renamed to
  "Selected historical deaths-per-output estimates (not directly comparable)"
  with a prominent "not a safety ranking" warning. Added a bold "partial,
  source-traceable research register" notice and retitled the page to
  "Mining Accidents in Türkiye: A Public Research Register".
- Datapackage: replaced every `any` field type with proper string/date/
  datetime/number/integer types, constraints (non-negative casualties, lat/lon
  ranges, date_precision enum, required keys), primary keys and cross-resource
  foreign keys. Each export now also writes a machine-readable
  `validation_report.json` (types, ranges, enums, required fields, and the
  coordinate-precision conditional) and records its result in the manifest.
- Source-dependent review items (revised İSİG 2016/2018/2019 totals, the
  Amasra 42→43 cumulative structure, an access-date/day-inversion parser
  guard) are logged as pending in docs/corrections_log.csv, not applied,
  because acting would change canonical values without a source we hold.

### Changed: readability and language polish (2026-07-24, owner feedback)
- The record and site tables now scroll inside their panels (pinned headers,
  fixed max height) so a long list no longer pushes the rest of the page down.
- The Turkish text was rewritten for natural, fluent phrasing throughout
  (lede, captions, story chapters, tooltips, footer); stiff literal
  constructions and translationese were removed.
- Neutral, non-political framing: the "remembrance and accountability" wording
  became "remembrance and documentation" (TR: "anmak ve belgelemek"), and the
  speculative "If nothing changes" projection panel was removed. This is a
  documentation project, not an accountability instrument.
- No long dashes anywhere in display text: em/en dashes were replaced with
  commas, colons or sentence breaks across the page, the README and generated
  file headers. Project-assigned descriptive incident titles were retitled the
  same way through superseding claim_decisions (logged as `style_retitle` in
  docs/corrections_log.csv); no factual value changed, and the auto-title
  generator now uses a comma.

### Added — bilingual page & GitHub Pages (2026-07-18, owner feedback)
- The dashboard is fully bilingual: a Türkçe/English switcher in the nav
  (browser-language default, persisted), covering every caption, chapter,
  tooltip, table, legend, download and footer; dates and numbers follow the
  locale ("7 Mart 1983", "1.086"); mechanisms and policy events use their
  Turkish labels in Turkish. The map caption now states explicitly that a
  missing site diamond never means no mine — the sites layer holds only what
  open data documents.
- GitHub Pages workflow (.github/workflows/pages.yml): publishes the
  committed self-contained dashboard (dashboard/artifact.html) as the site
  index on every push; no build step, no external requests.

### Added — province color scale (2026-07-18, owner feedback)
- The map now represents every published record: provinces are shaded on a
  sequential red scale by people lost there (fixed breaks 1/5/20/100/300+,
  filter-aware, in both the SVG and Leaflet variants), so records without
  published coordinates are no longer hidden — hovering a province lists
  them, along with the province's documented site counts. The dashed
  province-summary circles are replaced by the shading; carnations continue
  to mark records with source-stated coordinates.

### Fixed — QA pass (2026-07-18)
- New automated checks: QC-W06 (exported site located outside Türkiye — the
  source's country statement is wrong) and QC-W07 (multiple exported sites
  sharing identical coordinates — source copy error). Both caught real
  defects on first run: Collum Coal Mine (in Zambia, erroneous P17=TR on
  Wikidata) is now OUT_OF_SCOPE and excluded; Sart altın madeni carried
  Mastra's exact coordinates — its coordinate-derived values are suppressed
  as COORD_CONFLICT. Editorial markers now survive mechanical re-parses.
- Contract compliance: `casualty_status='disputed'` is finally *displayed*
  — "toll disputed" badge in the records table, a sentence in map popups,
  and a column in the CSV download (Amasra).
- Display consistency: commodity labels unified to English (source wording
  kept in the tooltip); "not classified" → "not stated in sources"; chart
  gains a "people" unit label; identical-coordinate site pins are nudged
  apart so both stay visible; footer states records-in-review and
  withdrawn-after-audit counts with a pointer to the corrections log.

### Fixed — external audit corrections (2026-07-17, owner-forwarded)
Register: 51 published records / 1,086 deaths (was 46 / 976). Every action is
in `docs/corrections_log.csv` with original value, corrected value, and
rationale; unverifiable audit items are logged PENDING, never applied.
- **Parser root causes**: citation `<ref>` markup is stripped before date/
  death extraction (five records had carried a citation's *access date* as
  the accident date); monthly/aggregate summary bullets ("… ayında madenlerde
  yaşanan iş kazalarında…", "raporuna göre en az…", "iki ayrı kazada") are
  skipped entirely; death-verb coverage widened (ölürken/ölüm/yaşamını
  kaybet/çalışan); soft hyphens stripped; the article lead now contributes
  mechanisms alongside the infobox type (İliç: çökme AND heyelan).
- **Withdrawn**: the five false 2025-01-22 records, the conflated Bartın
  2014-11-01 record (split into Amasra/Bartın 2 deaths + Gelik/Zonguldak 1
  death, wagon collision), 25 never-published access-date/aggregate draft
  artifacts, and re-parse/title duplicates (merged with redirects).
- **Added to the register** (from the same assessed sources after the
  fixes): Yeni Çeltek 1990 (68), Yeni Çeltek 1983 (5), Küre 2004 (19),
  Odaköy/Dursunbey 2010 (17), Çöllolar 2011 (11), Şirvan 2016 (16), Gelik
  2024 (1), Mengen 2024 (1), Şirvan 2024 (3).
- **Amasra**: `casualty_status = disputed` (TBMM documents 43 cumulative
  deaths; assessed sources still say 42/27 — open question #20).
- **Soma**: `gas_explosion`/`methane` classifications demoted to the review
  queue; `fire` remains the established mechanism.
- **Sites**: commodity now chosen from ALL stated products plus the site's
  own name (Çöpler/Efemçukuru → gold, Çayeli/Murgul → copper); provinces
  from robust point-in-polygon with stated-vs-coordinates conflicts logged
  (Hasançelebi → Malatya); Soma Kömür Madeni → Manisa; Kışladağ duplicate
  merged; Garp Linyitleri marked operating directorate; ancient quarries
  and regional aggregates typed and kept off the operational map
  (facility_types v1.1).
- **Display**: dates render at recorded precision ("April 2005", never
  "2005-04-01"); the records table is labeled "Accident records currently
  documented in the project" — explicitly not a complete registry.

### Changed — carnations, commodity colors, names & downloads (2026-07-16, owner feedback)
- All person figures replaced with red carnations (karanfil) — the memorial
  flower: story marks, map accident markers (Leaflet + SVG), legend swatches.
  Red now consistently encodes loss across the page (marks, chart bars,
  mechanism/rate fills, accents); blue remains links only.
- Mining sites colored by commodity group — coal & lignite, metal ores,
  industrial minerals, not-stated — with a full map legend and colored chips
  in the sites table. Palette validated with the dataviz six-check validator
  (CVD + contrast) against the page surface.
- Province-name fixes: `province_centroids.csv` had Konya filed under Rize's
  plate code (53) and Uşak under Tunceli's (62), and Hakkâri misspelled —
  repaired and now validated 81/81 against `turkey_admin_areas.csv`. The
  dashboard resolves names from the full province vocabulary (centroids are
  fallback), and the public export gains `province_name` columns in
  `incidents.csv` and `facilities.csv`.
- "Take the data with you" panel: filter-aware CSV downloads (accident
  records, mining sites) and a JSON download of everything shown, generated
  client-side; caption points to the canonical checksummed export in
  `data/public/`.

### Changed — map, marks & data completeness (2026-07-16, owner feedback)
- Vector map rebuilt on Natural Earth 10m admin-1 geometry
  (`data/reference/tur_provinces.geo.json`, public domain): all 81 province
  boundaries drawn per-path, replacing the coarse country outline.
- One-mark-one-person fields and map accident markers now render as small
  human figures (CSS-mask / SVG pictograms; figure size = people lost on the
  map); undercount marks are gray figures instead of hollow boxes.
- Data completeness: quarry class added to site discovery (Wikidata has no
  further TR items — 78 is everything open data documents); linked-article
  infobox coordinates fetched for site items without P625 (+4 sites located);
  province derived from source-stated coordinates by point-in-polygon
  (`geo.py`, recorded as a derivation — implementation note E); infobox
  injury counts (`yaralı sayısı=`) extracted and decided alongside deaths;
  `link_incident_facilities` copies facility coordinates onto incidents via
  recorded manual_override decisions under a strict name+province blocking
  rule (implementation note F, STATUS: PROPOSED — zero links with current
  generated titles, engages as named records arrive).

### Added — active-sites layer, explorer filters & story prologue (2026-07-15)
- Migration 002: facilities gain `commodity_code`/`commodity_label`,
  `operational_status`, `external_ref`; organizations gain home-country
  columns (`country_code`/`country_label`) and `external_ref`; new
  `facility_organization_roles` table mirrors the incident role table
  (claim-backed, assertion + review statuses). New vocabularies
  `facility_types.csv` and `commodities.csv`.
- `wikidata_sites` adapter + `ingest-sites` CLI/make target: mining and
  quarrying site items in Türkiye (SPARQL P31/P279* mine, P17 TR) become a
  claim-backed facilities *context registry* — name, type, commodity,
  location, province, operator/owner with the company's home country where
  the source states them. 75 sites registered; coverage honestly labeled
  partial (open question #19: GEM tracker and MAPEG licence data registered
  `TO_ASSESS` for fuller company/status coverage).
- Public export gains `facilities.csv` + `facility_organization_roles.csv`
  (reviewed role rows only, assertion status always shipped).
- Infobox operating-company extraction for accident articles
  (`işletmeci|işleten|operator=`), with a ≥2-independent-documents
  corroboration threshold before an incident operator role row is marked
  reviewed/exportable (current sources state operators in prose only, so
  none auto-published).
- Dashboard: scroll-driven story prologue (pinned one-mark-one-person canvas;
  chapters per era 1983→today, the single largest loss, the İSİG undercount
  ghosts; reduced-motion static fallback), interactive filter bar
  (province / mechanism / year range / site commodity) driving map and
  tables, active-sites map layer (muted diamonds; Accidents/Sites/Both
  toggle) in both Leaflet and SVG variants, and a documented-sites table
  with operator and company home country columns.

### Added
- Phase 0: repository scaffolding, protocol document templates, open-questions
  register, configuration files, issue templates.
- Phase 1: initial schema migration (all evidence/decision/canonical/audit
  tables, CHECK constraints, indices, append-only triggers), checksummed
  migration runner with `schema.sql` snapshot, 14 controlled-vocabulary CSVs
  (including the 81 provinces) with validating loader, `create-db` CLI.
- Phase 2: Pydantic v2 models for every table, Pandera schemas at CSV
  boundaries, Turkish-aware normalization (explicit İ/ı handling), geography
  precision rules, duplicate-candidate detection, provenance utilities,
  adapter contract with conduct rules, four stub adapters, fully implemented
  manual CSV/YAML importer with synthetic example data.
- Phase 3: reviewer-decision recording with supersession and code-only
  canonical promotion, quality-check suite (9 critical + 6 warning checks),
  seven-rule publication threshold with deterministic byte-identical exports
  (datapackage + sha256 manifest), review-packet generator.
- Phase 4: twelve empty pilot packet slots, CLI test coverage, full README
  with architecture and next-stage plan.
- Reviewer CLI (`decide`, `assign-public-id`, `merge`) so decisions are
  recorded through tooling as the manual review protocol requires,
  `import-registry` command synchronizing `docs/source_registry.csv` into the
  `source_registry` table watched by QC-W05, and a GitHub Actions CI workflow
  (lint, vocabulary validation, tests, schema-snapshot sync check).

### Changed — data-collection stage (project owner directive, 2026-07-13)
- Foundation constraints 1-2 (no network for data / no factual data)
  superseded for assessed open sources; recorded in CLAUDE.md and the source
  registry. Constraints 3-7 remain fully in force.

### Added — analysis layer & humane redesign (2026-07-14)
- `analysis.py`: recording-undercount (coverage gap vs İSİG totals), rate
  context with documented denominators (deaths per 100M tonnes, press-cited),
  curated policy timeline (`data/vocabularies/policy_events.csv`), and a
  cost-of-inaction baseline (Poisson-floored interval) — all documented in
  `docs/analysis_methods.md` as STATUS: PROPOSED (open questions #17, #18);
  incident-level ML prediction explicitly rejected as indefensible.
- Dashboard redesigned as a humane public record: one-mark-one-person hero
  (976 marks + 905 outlined marks for counted-but-unrecorded deaths),
  narrative sentences from data, "on this day" remembrance, undercount
  columns and policy markers on the chart, rate comparison, and an
  "If nothing changes" card. Adaptive map (Leaflet or embedded vector);
  `build-artifact` renders the same template into a committed
  self-contained `dashboard/artifact.html`.

### Added — data-collection stage
- Implemented Wikidata/Wikipedia adapter (polite rate-limited fetching,
  immutable raw storage, mechanical vs `ai_assisted` extraction honesty) and
  `ingest-wikidata` orchestration: claims → deterministic bulk accept
  decisions under a named human reviewer → scope → publication sign-off for
  complete records only.
- First real seed: 9 incidents, 23 source documents, 84 claims; 5 records
  published (Karadon 2010, Soma 2014, Amasra 2022, Çöpler/İliç 2024, Zara
  2025); prose-extracted values wait in the mandatory review queue.
- Committed public export in `data/public/` and a static dashboard
  (`dashboard/index.html` + generated `data.js`): precision-aware Leaflet map
  (vendored library), deaths-by-year chart, table view, light/dark modes,
  pipeline-status tiles.
- Historic extension + cause coding (project owner directive, 2026-07-14):
  navbox + list-article discovery on tr.wikipedia brings per-incident records
  back to 1983 (46 published incidents, 976 recorded deaths); pre-2010
  incidents are now in scope. Mechanical cause extraction populates the
  four-axis `incident_classifications` (Wikidata P31 classes + Turkish
  incident-type phrases -> event mechanism/hazard, 67 source-backed rows).
  Death sentences with multiple numbers are ambiguity-guarded into the
  human-review queue instead of auto-published; list bullets matching an
  existing incident (province + date ±3 days) attach as corroborating claims
  instead of duplicates. İSİG Meclisi annual miner-death totals (2012-2025)
  land in `aggregate_occupational_statistics` with comparability notes and
  appear on the dashboard as a clearly-labeled context series; the dashboard
  also gains a mechanism breakdown and per-record mechanism display.
