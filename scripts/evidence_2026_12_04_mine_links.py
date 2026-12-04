"""Evidence pass of 4 December 2026: the documented mine an accident happened at.

Role in the evidence flow: source document -> claim -> reviewer decision ->
canonical value. ``incidents.facility_id`` is a decided field (review.py), so
each link is a claim carrying the quote that names the mine and an
``accept_claim`` decision on it. Quotes are checked verbatim against the stored
document before anything is written (the machinery of
``scripts/evidence_2026_12_04_mine_type.py``); re-running changes nothing.

The rule (open question 50, STATUS: PROPOSED — awaiting editorial decision):
a record is linked to a documented site only where its source names that mine
or the works that run it ("Armutçuk Müessesesinin maden ocağında", "Karadon
Taşkömürü İşletme Müessesesi'nin işlettiği kömür madeninde", "Çöpler Altın
Madeni"), and the register holds exactly one site that the name can mean. A
place that holds several mines is not enough: Ermenek 2003, Soma 2026 (Eynez,
a different company from 2014) and Orhaneli stay unlinked.

Decisions are taken under the owner's delegation of 2026-11-15 and carry the
reviewer string given on the command line (open question 44).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import evidence_2026_11_15 as ev  # noqa: E402
import evidence_2026_11_17 as e17  # noqa: E402
import evidence_2026_12_04_mine_type as mt  # noqa: E402
from mining_accidents.database import get_connection  # noqa: E402

#: The 1992 parliamentary speech has no stored copy; its passage is on file.
mt.EXCERPT_ONLY["tbmm_1992"] = 2

#: (public id, document key, site external_ref, quote naming the mine)
LINKS: tuple[tuple[str, str, str, str], ...] = (
    (
        "TR-MINE-1983-0001",
        "list",
        "wikidata:Q16251758",
        "Armutçuk beldesindeki taş kömürü ocağında",
    ),
    (
        "TR-MINE-2015-0002",
        "list",
        "wikidata:Q16251758",
        "Türkiye Taşkömürü Kurumuna bağlı Armutçuk Müessesesinin maden ocağında",
    ),
    (
        "TR-MINE-1983-0002",
        "list",
        "wikidata:Q16959210",
        "Kozlu ilçesinde TTK'ya ait kömür ocağında",
    ),
    ("TR-MINE-1987-0001", "list", "wikidata:Q16959210", "TTK'nin Zonguldak Kozlu kömür ocağında"),
    ("TR-MINE-1992-0001", "tbmm_1992", "wikidata:Q16959210", "Kozlu Taş Kömürü Maden Ocağı'nda"),
    (
        "TR-MINE-2013-0002",
        "report",
        "wikidata:Q16959210",
        "Kozlu - ZONGULDAK TTK’ya ait kömür ocağında",
    ),
    (
        "TR-MINE-2010-0001",
        "list",
        "wikidata:Q16852311",
        "Karadon Taşkömürü İşletme Müessesesi'nin işlettiği kömür madeninde",
    ),
    (
        "TR-MINE-2022-0001",
        "amasra_wp",
        "wikidata:Q114678822",
        "Türkiye Taşkömürü Kurumu Amasra Müessese Müdürlüğü'ne bağlı maden ocağında",
    ),
    (
        "TR-MINE-2011-0001",
        "list",
        "wikidata:Q16258699",
        "Afşin Elbistan'daki özel bir işletmeye bağlı Çöllolar maden ocağında",
    ),
    ("TR-MINE-2024-0001", "list", "wikidata:Q16833789", "Çöpler Altın Madeni işletmesinde"),
    (
        "TR-MINE-1995-0001",
        "list",
        "wikidata:Q117471695",
        "Sorgun ilçesinde, Matsan Madencilik Şirketi'ne ait kömür ocağında",
    ),
    ("TR-MINE-2014-0001", "soma_wp", "wikidata:Q16837830", "Soma Eynez bölgesindeki maden"),
)


def link(run: mt.MineTypePass, public_id: str, key: str, ref: str, quote: str) -> None:
    incident_id = run.incident(public_id)
    site = run.conn.execute(
        "SELECT facility_id, facility_name_tr FROM facilities WHERE external_ref = ?", (ref,)
    ).fetchone()
    if site is None:
        sys.exit(f"aborted: site {ref} is not in this database")
    current = run.conn.execute(
        "SELECT facility_id FROM incidents WHERE incident_id = ?", (incident_id,)
    ).fetchone()[0]
    if current == site["facility_id"]:
        return
    claim_id = run.claim(
        key, incident_id, "facility_id", str(site["facility_id"]), quote, subject="incident"
    )
    run.decide(
        incident_id,
        "facility_id",
        claim_id,
        f"The source names the mine: {site['facility_name_tr']} ({ref}). "
        "Linked under open question 50 (PROPOSED).",
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--db-path", default="database/mining_accidents.sqlite")
    parser.add_argument("--reviewer", required=True)
    args = parser.parse_args()
    ev.DOCUMENTS.update(e17.NEW_DOCUMENTS)
    conn = get_connection(args.db_path)
    try:
        run = mt.MineTypePass(conn, args.reviewer)
        run.load_documents()
        for _public_id, key, _ref, quote in LINKS:
            run.verify(key, quote)
        for public_id, key, ref, quote in LINKS:
            link(run, public_id, key, ref, quote)
        print(run.counts)
    finally:
        conn.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
