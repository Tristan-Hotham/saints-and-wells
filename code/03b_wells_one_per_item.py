"""Step 3b (correction): count each Wikidata holy well once.

The Wikidata extract returns one row per coordinate statement, so an item with several coordinates
appeared several times in data/holy_wells.csv and in the well counts. This step keeps the first row
of each item in data/holy_wells.csv (one row per Wikidata item), writes every coordinate row to
data/holy_well_points.csv, and recomputes the "wells" block of data/results.json from the
one-row-per-item table. No repeated item has conflicting dedications. 03_analyse.py now applies
the same rule when it is run from the raw extracts.
Run: python3 03b_wells_one_per_item.py
"""
import csv, io, json, os, collections
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
p = os.path.join(ROOT, "data", "holy_wells.csv")
pts = os.path.join(ROOT, "data", "holy_well_points.csv")
src = pts if os.path.exists(pts) else p
raw = open(src, "rb").read().decode("utf-8")
rows = list(csv.DictReader(io.StringIO(raw, newline="")))
fields = ["qid", "country", "lon", "lat", "label", "dedication", "source"]
if not os.path.exists(pts): open(pts, "wb").write(raw.encode("utf-8"))
seen = {}
for r in rows:
    if r["qid"] in seen:
        assert seen[r["qid"]]["dedication"] == r["dedication"] and seen[r["qid"]]["country"] == r["country"], r["qid"]
    else:
        seen[r["qid"]] = r
u = list(seen.values())
with open(p, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(u)
R = json.load(open(os.path.join(ROOT, "data", "results.json")))
old = R["wells"]; CEL = set(R["celtic_members"])
cs = {x["key"]: x["church_share"] for x in old["ie_top"]}
for r in csv.DictReader(open(os.path.join(ROOT, "data", "country_dedications.csv"), encoding="utf-8")):
    if r["country"] == "IE": cs.setdefault(r["dedication"], float(r["share_of_identified"]))
wc = collections.Counter(x["country"] for x in u)
ie = [x for x in u if x["country"] == "IE"]; ie_id = [x for x in ie if x["dedication"]]
iek = collections.Counter(x["dedication"] for x in ie_id)
gbw = [x for x in u if x["country"] == "GB" and x["dedication"]]
R["wells"] = {"n": len(u), "n_coordinate_rows": len(rows), "by_country": dict(wc.most_common()), "n_identified": sum(1 for x in u if x["dedication"]),
              "ie_n": len(ie), "ie_identified": len(ie_id),
              "ie_top": [{"key": k, "n": v, "share": v / len(ie_id), "church_share": cs.get(k, 0.0)} for k, v in iek.most_common(10)],
              "gb_identified": len(gbw), "gb_top": [{"key": k, "n": v} for k, v in collections.Counter(x["dedication"] for x in gbw).most_common(6)],
              "ie_celtic_share": sum(1 for x in ie_id if x["dedication"] in CEL) / len(ie_id), "ie_church_celtic_share": old["ie_church_celtic_share"],
              "excluded_outside_study": old["excluded_outside_study"],
              "unit": "one row per Wikidata item; items with several coordinate statements are counted once"}
json.dump(R, open(os.path.join(ROOT, "data", "results.json"), "w"), indent=1)
W = R["wells"]
print(W["n"], W["by_country"], W["ie_n"], W["ie_identified"], round(W["ie_celtic_share"], 4))
for x in W["ie_top"]: print(x["key"], x["n"], round(x["share"] * 100, 1), round(x["church_share"] * 100, 1))
