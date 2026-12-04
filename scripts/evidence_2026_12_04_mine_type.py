"""Evidence pass of 4 December 2026: the type of mine, where a source names it.

Role in the evidence flow: source document -> claim -> classification. It
reuses the machinery of ``scripts/evidence_2026_11_15.py``: every quote is
checked verbatim against the stored document before anything is written, a
quote that cannot be found aborts the run, AI-assisted claims are created
``needs_review`` and reviewed as a logged act, and a classification is added
only with the claim it rests on. Re-running changes nothing.

What it records. For an accident record, the mineral the mine produced, as
the source states it, coded against the commodity vocabulary the sites use
(classification system ``project_commodity``, migration 007). The coding rule
is open question 49, STATUS: PROPOSED — awaiting editorial decision:

* A record is coded only where the quote names the mine by its mineral
  ("kömür ocağında", "krom madeninde", "mermer ocağında"), names the works it
  belongs to by their mineral ("Gediz Linyit İşletmesi", "Türkiye Taşkömürü
  Kurumu"), or says that mineral was being produced there.
* "Taş kömürü" or a hard-coal works is ``coal``; "linyit" is ``lignite``;
  "kömür" alone is ``coal_unspecified``. Nothing is inferred from the kind of
  event: a firedamp explosion does not make a mine a coal mine here.
* A record whose sources only say "maden ocağı" stays uncoded, and the page
  says the type is not stated.

Two documents have no stored copy: the Bayat 2004 bulletin and the Gediz 2005
statement. Their passages are already on file in reviewed claims, and a quote
from either is accepted only when it lies word for word inside one of those
passages.

Privacy. Some list entries name the worker who died. No quote here reaches
those words.

Decisions are taken under the owner's delegation of 2026-11-15 and carry the
reviewer string given on the command line (open question 44).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import evidence_2026_11_15 as ev  # noqa: E402
import evidence_2026_11_17 as e17  # noqa: E402
from mining_accidents import review, validators, vocabularies  # noqa: E402
from mining_accidents.database import get_connection  # noqa: E402

SYSTEM = "project_commodity"

#: Archived Wikipedia articles, by source_document_id.
ARTICLES = {"soma_wp": 13, "amasra_wp": 23}
#: Documents with no stored copy, read through the passages already on file.
EXCERPT_ONLY = {"bayat": 5, "gediz": 6}

#: (public id, document key, commodity code, quote)
MINE_TYPES: tuple[tuple[str, str, str, str], ...] = (
    ("TR-MINE-1983-0001", "list", "coal", "Armutçuk beldesindeki taş kömürü ocağında"),
    ("TR-MINE-1983-0002", "list", "coal_unspecified", "Kozlu ilçesinde TTK'ya ait kömür ocağında"),
    ("TR-MINE-1987-0001", "list", "coal_unspecified", "TTK'nin Zonguldak Kozlu kömür ocağında"),
    ("TR-MINE-1990-0001", "list", "coal_unspecified", "Amasra ilçesinde kömür ocağında"),
    (
        "TR-MINE-1990-0002",
        "list",
        "coal_unspecified",
        "özel bir kömür işletmesine ait maden ocağında",
    ),
    ("TR-MINE-1992-0001", "list", "coal", "Kozlu ilçesindeki taş kömürü ocağında"),
    (
        "TR-MINE-1995-0001",
        "list",
        "coal_unspecified",
        "Matsan Madencilik Şirketi'ne ait kömür ocağında",
    ),
    ("TR-MINE-2003-0001", "list", "coal_unspecified", "özel bir firmanın işlettiği kömür ocağında"),
    ("TR-MINE-2004-0001", "bayat", "coal_unspecified", "özel bir şirkete ait kömür ocağında"),
    ("TR-MINE-2004-0002", "list", "copper", "Küre ilçesinde bulunan yer altı bakır ocağında"),
    ("TR-MINE-2005-0001", "gediz", "lignite", "Gediz Linyit İşletmesi'nin 7 Numaralı ocağında"),
    (
        "TR-MINE-2006-0001",
        "list",
        "coal_unspecified",
        "tarafından işletilen yer altı kömür ocağında",
    ),
    (
        "TR-MINE-2010-0001",
        "list",
        "coal",
        "Karadon Taşkömürü İşletme Müessesesi'nin işlettiği kömür madeninde",
    ),
    ("TR-MINE-2010-0002", "report", "coal_unspecified", "Keşan - EDİRNE Yeraltı kömür madeninde"),
    ("TR-MINE-2010-0003", "list", "chromium", "Orhaneli ilçesinde krom ocağında"),
    (
        "TR-MINE-2010-0004",
        "report",
        "coal_unspecified",
        "Dursunbey - BALIKESİR Yeraltı kömür ocağında",
    ),
    (
        "TR-MINE-2010-0005",
        "report",
        "coal_unspecified",
        "Uzunköprü – EDİRNE Yeraltı kömür ocağında",
    ),
    (
        "TR-MINE-2011-0001",
        "report",
        "coal_unspecified",
        "Afşin-Elbistan - Açık ocak kömür sahasında",
    ),
    ("TR-MINE-2012-0001", "report", "coal_unspecified", "Soma - MANİSA Yeraltı kömür ocağında 1"),
    ("TR-MINE-2013-0002", "list", "coal", "Türkiye Taşkömürü Kurumu'na ait kömür ocağında"),
    ("TR-MINE-2014-0001", "soma_wp", "coal_unspecified", "Soma ilçesindeki kömür madeninde"),
    ("TR-MINE-2014-0004", "report", "coal_unspecified", "Ermenek - KARAMAN Yeraltı kömür ocağında"),
    ("TR-MINE-2014-0009", "list", "coal_unspecified", "Elmas Madenciliğe ait kömür ocağında"),
    ("TR-MINE-2014-0011", "list", "coal_unspecified", "Altınyazı köyünde özel bir kömür ocağında"),
    (
        "TR-MINE-2014-0012",
        "amasra_2014",
        "coal",
        "Türkiye Taşkömürü Kurumu’na bağlı Amasra-B Sahasının",
    ),
    (
        "TR-MINE-2014-0013",
        "list",
        "coal_unspecified",
        "Gelik beldesinde ruhsatsız olarak işletilen kömür ocağında",
    ),
    (
        "TR-MINE-2015-0002",
        "list",
        "coal",
        "Türkiye Taşkömürü Kurumuna bağlı Armutçuk Müessesesinin maden ocağında",
    ),
    (
        "TR-MINE-2015-0003",
        "list",
        "chromium",
        "Karacaören Mahallesi'ndeki bir krom madeni ocağında",
    ),
    ("TR-MINE-2015-0007", "report", "chromium", "Yeşilova-BURDUR Yeraltı krom madeninde"),
    ("TR-MINE-2016-0001", "list", "copper", "Madenköy yakınlarındaki bakır madeninde"),
    ("TR-MINE-2017-0001", "report", "coal_unspecified", "Kemer - ANTALYA Yeraltı kömür ocağında"),
    (
        "TR-MINE-2017-0002",
        "report",
        "coal_unspecified",
        "Kilimli- ZONGULDAK Yeraltı kömür ocağında",
    ),
    (
        "TR-MINE-2017-0003",
        "report",
        "coal_unspecified",
        "Şırnak Açık ocak kömür madenindeki heyelanda",
    ),
    ("TR-MINE-2019-0003", "report", "feldspar", "Milas – MUĞLA Açık ocak feldspat madeninde"),
    ("TR-MINE-2019-0004", "report", "marble", "Ağlı - KASTAMONU Mermer ocağında"),
    (
        "TR-MINE-2020-0001",
        "report",
        "coal_unspecified",
        "Soma - MANİSA Yeraltı kömür ocağında meydana",
    ),
    (
        "TR-MINE-2021-0002",
        "list",
        "chromium",
        "Palu ilçesindeki krom madeni çıkarılan özel maden ocağında",
    ),
    (
        "TR-MINE-2021-0004",
        "list",
        "coal_unspecified",
        "özel bir şirkete ait maden ocağında sabah saatlerinde kömür üretimi sırasında",
    ),
    ("TR-MINE-2021-0006", "list", "magnesite", "Harmancık ilçesinde manyezit taş ocağında"),
    ("TR-MINE-2021-0008", "list", "marble", "Çal ilçesinde mermer ocağında"),
    (
        "TR-MINE-2022-0001",
        "amasra_wp",
        "coal",
        "Türkiye Taşkömürü Kurumu Amasra Müessese Müdürlüğü'ne bağlı maden ocağında",
    ),
    ("TR-MINE-2024-0001", "list", "gold", "Çöpler Altın Madeni işletmesinde"),
    (
        "TR-MINE-2024-0005",
        "list",
        "coal",
        "Türkiye Taşkömürü Kurumu Gelik Müessesesi'ne ait maden ocağında",
    ),
    ("TR-MINE-2025-0001", "list", "coal_unspecified", "Sivas Zara'da kömür ocağında"),
    ("TR-MINE-2026-0001", "soma_2026", "coal_unspecified", "İmbat Madencilikle ait kömür ocağında"),
)

RULE = (
    "Type of mine as the source states it (open question 49, PROPOSED): the mine or its "
    "works is named by its mineral, or the mineral is said to be produced there. Nothing "
    "is inferred from the kind of event."
)


class MineTypePass(ev.Pass):
    def load_documents(self) -> None:
        super().load_documents()
        for key, document_id in ARTICLES.items():
            path = self.conn.execute(
                "SELECT local_raw_path FROM source_documents WHERE source_document_id = ?",
                (document_id,),
            ).fetchone()[0]
            wikitext = Path(path).read_text(encoding="utf-8")
            self.texts[key] = ev._key(re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", wikitext))
            self.documents[key] = document_id
        for key, document_id in EXCERPT_ONLY.items():
            rows = self.conn.execute(
                "SELECT short_evidence_excerpt FROM claims WHERE source_document_id = ? "
                "AND review_status = 'reviewed' AND short_evidence_excerpt IS NOT NULL",
                (document_id,),
            ).fetchall()
            self.texts[key] = " \n ".join(ev._key(r[0]) for r in rows)
            self.documents[key] = document_id

    def claim(
        self,
        key: str,
        incident_id: int,
        field: str,
        value: str,
        quote: str,
        subject: str = "classification",
        method: str = "ai_assisted",
    ) -> int:
        """As ``ev.Pass.claim``, recorded under this pass's extractor version."""
        self.verify(key, quote)
        validators.validate_excerpt_word_cap(quote)
        document_id = self.documents[key]
        row = self.conn.execute(
            "SELECT claim_id, review_status FROM claims WHERE source_document_id = ? "
            "AND incident_id = ? AND field_name = ? AND normalized_value = ? "
            "AND short_evidence_excerpt = ?",
            (document_id, incident_id, field, value, quote),
        ).fetchone()
        if row:
            claim_id, status = int(row["claim_id"]), row["review_status"]
        else:
            status = "needs_review"
            cur = self.conn.execute(
                "INSERT INTO claims (incident_id, source_document_id, claim_subject_type, "
                "field_name, raw_value, normalized_value, short_evidence_excerpt, "
                "extraction_method, extractor_version, assertion_status, review_status) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'mine_type_2026_12_04', 'reported', ?)",
                (incident_id, document_id, subject, field, value, value, quote, method, status),
            )
            claim_id = int(cur.lastrowid)
            self.counts["claims"] += 1
        if status != "reviewed":
            self.review_claim(claim_id, f"quote verified verbatim in document {document_id}")
        return claim_id

    def classify_type(self, public_id: str, key: str, code: str, quote: str) -> None:
        validators.validate_classification_code(SYSTEM, code)
        incident_id = self.incident(public_id)
        if self.conn.execute(
            "SELECT 1 FROM incident_classifications WHERE incident_id = ? "
            "AND classification_system = ?",
            (incident_id, SYSTEM),
        ).fetchone():
            return
        claim_id = self.claim(key, incident_id, "commodity", code, quote, subject="classification")
        entry = next(e for e in vocabularies.load_vocabulary("commodities") if e.code == code)
        self.conn.execute(
            "INSERT INTO incident_classifications (incident_id, classification_system, "
            "classification_code, classification_label_tr, classification_label_en, "
            "assertion_status, source_claim_id, review_status) "
            "VALUES (?, ?, ?, ?, ?, 'reported', ?, 'reviewed')",
            (incident_id, SYSTEM, code, entry.label_tr, entry.label_en, claim_id),
        )
        review.log_review_action(
            self.conn,
            self.reviewer,
            "classification_added",
            "incident",
            incident_id,
            after_summary=f"{SYSTEM}={code} (claim {claim_id})",
            notes=f"{RULE} {ev.DELEGATION}",
        )
        self.conn.commit()
        self.counts["classifications"] += 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--db-path", default="database/mining_accidents.sqlite")
    parser.add_argument("--reviewer", required=True)
    args = parser.parse_args()
    ev.DOCUMENTS.update(e17.NEW_DOCUMENTS)
    conn = get_connection(args.db_path)
    try:
        run = MineTypePass(conn, args.reviewer)
        run.load_documents()
        # Check every quote before writing anything.
        for _public_id, key, _code, quote in MINE_TYPES:
            run.verify(key, quote)
        for public_id, key, code, quote in MINE_TYPES:
            run.classify_type(public_id, key, code, quote)
        print(run.counts)
    finally:
        conn.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
