#!/usr/bin/env python3
"""Append a cleared payment. Amount is dollars."""

import json
import sys
from datetime import date
from pathlib import Path

if len(sys.argv) < 3:
    sys.exit("usage: record.py DOLLARS FROM [NOTE]")

dollars = float(sys.argv[1])
who = sys.argv[2]
note = sys.argv[3] if len(sys.argv) > 3 else ""
root = Path(__file__).resolve().parents[1]
path = root / "ledger" / "revenue.json"
data = json.loads(path.read_text())
cents = int(round(dollars * 100))
data["entries"].append(
    {
        "date": date.today().isoformat(),
        "amount_cents": cents,
        "from": who,
        "note": note,
    }
)
data["collected_cents"] = int(data["collected_cents"]) + cents
path.write_text(json.dumps(data, indent=2) + "\n")
print(f"Recorded ${cents / 100:,.2f} from {who}")
