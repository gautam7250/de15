import json
from pathlib import Path

here = Path(__file__).parent                  # this script's folder
source = here.parent / "project5/users.json"  # output of Project 5
rows = json.loads(source.read_text())         # read the data

# add three bad rows to test the checks
rows += [{"id": 1, "name": "Copy", "city": "Berlin"},
         {"id": 11, "name": "", "city": "Berlin"},
         {"id": None, "name": "Test", "city": "Munich"}]

good, bad, seen = [], [], set()               # results and ids already used
for row in rows:
    errors = []                               # problems in this row
    if row["id"] is None:
        errors.append("missing id")
    elif row["id"] in seen:
        errors.append("duplicate id")
    if not row["name"]:                       # empty text
        errors.append("missing name")
    if not row["city"]:
        errors.append("missing city")

    if errors:
        bad.append({**row, "errors": errors}) # keep the row and the reason
    else:
        good.append(row)
        seen.add(row["id"])

(here / "good.json").write_text(json.dumps(good, indent=2))
(here / "bad.json").write_text(json.dumps(bad, indent=2))
print("good:", len(good), "bad:", len(bad))
