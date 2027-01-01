import csv, json
from pathlib import Path

here = Path(__file__).parent                      # this script's folder
inbox = here / "input"

# sample settings and files for the demo
(here / "config.json").write_text(json.dumps({"required": ["id", "amount"]}))
(inbox / "a.csv").write_text("id,amount\n1,50\n2,70\n")
(inbox / "b.csv").write_text("id,amount\n2,70\n3,abc\n4,20\n")   # duplicate and bad value
(inbox / "c.csv").write_text("id,price\n5,10\n")                 # wrong columns

required = json.loads((here / "config.json").read_text())["required"]
good, rejected = {}, []                           # good is keyed by id

for path in sorted(inbox.glob("*.csv")):          # every CSV, in name order
    with path.open() as f:
        reader = csv.DictReader(f)
        if not set(required) <= set(reader.fieldnames or []):  # columns present?
            rejected.append(f"{path.name}: missing columns")
            continue                              # skip this file
        for row in reader:
            try:
                key, amount = int(row["id"]), int(row["amount"])
                good[key] = amount                # same id is stored only once
            except (ValueError, TypeError):
                rejected.append(f"{path.name}: bad row {row}")

(here / "output.json").write_text(json.dumps(good, indent=2))
(here / "rejected.json").write_text(json.dumps(rejected, indent=2))
print("loaded:", len(good), "rejected:", len(rejected), "total:", sum(good.values()))
