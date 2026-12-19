"""Build data/*.csv from GitHub's Innovation Graph (archive/raw/, run scripts/fetch.sh first).
    python3 scripts/build.py        (standard library only)

  data/github-developers.csv  developer accounts located in each economy at the end of each quarter, from 2020
  data/github-languages.csv   developers who pushed code to repositories in each of the 25 most-used programming
                              languages, by economy and quarter (TOP_N languages ranked by developers in the latest
                              quarter, summed across economies only to rank them)
Economy names come from DataHub's country list; EU (the EU aggregate GitHub reports) and XK (Kosovo) are named here.
Stops if an economy code has no name or a quarter repeats for an economy.
"""
import collections, csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "archive" / "raw"
TOP_N = 25
EXTRA = {"EU": "European Union", "XK": "Kosovo"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


names = {r["Code"]: r["Name"] for r in csv.DictReader(open(RAW / "country-list.csv", encoding="utf-8"))}
names.update(EXTRA)


def name(code):
    if code not in names:
        fail(f"no name for economy {code}")
    return names[code]


dev = list(csv.DictReader(open(RAW / "developers.csv", encoding="utf-8")))
out, seen = [], set()
for r in dev:
    key = (r["iso2_code"], r["year"], r["quarter"])
    if key in seen:
        fail(f"repeated {key}")
    seen.add(key)
    out.append({"quarter": f"{r['year']}-Q{r['quarter']}", "iso2": r["iso2_code"], "economy": name(r["iso2_code"]), "developers": r["developers"]})
out.sort(key=lambda r: (r["economy"], r["quarter"]))
with open(ROOT / "data" / "github-developers.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(out)

langs = [r for r in csv.DictReader(open(RAW / "languages.csv", encoding="utf-8")) if r["language_type"] == "programming"]
latest = max((r["year"], r["quarter"]) for r in langs)
rank = collections.Counter()
for r in langs:
    if (r["year"], r["quarter"]) == latest and r["iso2_code"] != "EU":
        rank[r["language"]] += int(r["num_pushers"])
top = [l for l, _ in rank.most_common(TOP_N)]
lout = [{"quarter": f"{r['year']}-Q{r['quarter']}", "iso2": r["iso2_code"], "economy": name(r["iso2_code"]), "language": r["language"],
         "developers_pushing": r["num_pushers"]} for r in langs if r["language"] in top]
lout.sort(key=lambda r: (r["economy"], r["quarter"], r["language"]))
with open(ROOT / "data" / "github-languages.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(lout[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(lout)
print(f"github-developers.csv: {len(out)} rows to {latest[0]}-Q{latest[1]}; github-languages.csv: {len(lout)} rows, languages: {', '.join(top)}")
