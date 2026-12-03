"""Proofreading of record titles, 3 December 2026.

Role in the evidence flow: canonical titles are decided fields, so each fix is
a superseding ``manual_override`` decision recorded through
``review.record_decision``, citing the claim the title was first taken from.
A title is a descriptive label, not a claim about the event, and no fact
changes here: capitalisation, wording that matches the other language, and one
title whose two languages named different things.

Re-runnable: a title already in its corrected form is left alone.
"""

from __future__ import annotations

import argparse

from mining_accidents import review
from mining_accidents.database import get_connection
from mining_accidents.models import ClaimDecision
from mining_accidents.normalization import normalize_tr

#: (public id, field, corrected title, reason)
FIXES: tuple[tuple[str, str, str, str], ...] = (
    (
        "TR-MINE-2010-0001",
        "canonical_title_tr",
        "Karadon maden kazası",
        "Sentence case, as every other title in the register.",
    ),
    (
        "TR-MINE-2010-0001",
        "canonical_title_en",
        "Karadon mine accident",
        "The English title now names the same event the Turkish one does.",
    ),
    (
        "TR-MINE-2010-0002",
        "canonical_title_en",
        "Küçükdoğanca mine accident",
        "'Mine accident', as every other English title.",
    ),
    (
        "TR-MINE-2010-0004",
        "canonical_title_en",
        "Odaköy mine accident",
        "'Mine accident', as every other English title.",
    ),
    (
        "TR-MINE-2024-0001",
        "canonical_title_tr",
        "İliç maden kazası (Çöpler)",
        "The two languages named different things (the province in Turkish, the mine "
        "in English). Both now name the district the accident is known by, with the mine.",
    ),
    (
        "TR-MINE-2024-0001",
        "canonical_title_en",
        "İliç mine accident (Çöpler)",
        "The two languages named different things (the province in Turkish, the mine "
        "in English). Both now name the district the accident is known by, with the mine.",
    ),
    (
        "TR-MINE-2026-0001",
        "canonical_title_en",
        "Soma mine accident (İmbat Madencilik)",
        "'Mine accident', as every other English title.",
    ),
)


def _anchor_claims(conn, incident_id: int, field: str) -> list[int]:
    """The claim the current title came from, else the record's first claim."""
    active = review.get_active_decision(conn, incident_id, field)
    if active is not None and active["selected_claim_id"] is not None:
        return [int(active["selected_claim_id"])]
    row = conn.execute(
        "SELECT claim_id FROM claims WHERE incident_id = ? ORDER BY claim_id LIMIT 1",
        (incident_id,),
    ).fetchone()
    return [int(row["claim_id"])]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--db-path", default="database/mining_accidents.sqlite")
    parser.add_argument("--reviewer", required=True)
    args = parser.parse_args()
    conn = get_connection(args.db_path)
    changed = 0
    try:
        for public_id, field, title, reason in FIXES:
            row = conn.execute(
                f"SELECT incident_id, {field} AS current FROM incidents "  # noqa: S608
                "WHERE public_incident_id = ?",
                (public_id,),
            ).fetchone()
            if row is None or row["current"] == title:
                continue
            incident_id = int(row["incident_id"])
            active = review.get_active_decision(conn, incident_id, field)
            review.record_decision(
                conn,
                ClaimDecision(
                    incident_id=incident_id,
                    field_name=field,
                    decision="manual_override",
                    manual_value=title,
                    rationale=f"Proofreading of titles, 2026-12-03. {reason} "
                    "A title is a descriptive label; no fact about the event changes.",
                    rationale_claim_ids=_anchor_claims(conn, incident_id, field),
                    reviewer=args.reviewer,
                    supersedes_decision_id=int(active["decision_id"]) if active else None,
                ),
            )
            if field == "canonical_title_tr":
                conn.execute(
                    "UPDATE incidents SET canonical_title_tr_normalized = ? WHERE incident_id = ?",
                    (normalize_tr(title), incident_id),
                )
                conn.commit()
            changed += 1
            print(f"{public_id} {field}: {row['current']!r} -> {title!r}")
    finally:
        conn.close()
    print(f"{changed} title(s) changed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
