"""Derive potentially linkable cohorts from catalog/components.csv.

Two components are linked when a student progressing on time (one grade per
year) would sit both: grade_seq_b - grade_seq_a == year_b - year_a.
grade_seq: primaria 1-6, secundaria 1-5 -> 7-11.

Output: catalog/cohorts.csv, one row per linked pair, plus the full chain each
cohort can be followed through. Linkage quality depends on scope:
  census-census  : (almost) the whole cohort observed twice
  census-sample  : the sampled students can be found in the census
  sample-sample  : only students in schools sampled both times
Linking requires a student identifier common to both databases (held by
MINEDU/UMC); documented_link records where MINEDU has reported such a link.
"""
import csv, os
from collections import defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
comp = list(csv.DictReader(open(os.path.join(ROOT, "catalog", "components.csv"), encoding="utf-8")))
comp = [c for c in comp if c["modality"] == "EBR"]  # EIB tracked separately
for c in comp:
    c["year"], c["grade_seq"] = int(c["year"]), int(c["grade_seq"])

DOCUMENTED = {  # (earlier component, later component): source
 ("ECE2013_2P", "ECE2019_2S"): "https://repositorio.minedu.gob.pe/handle/20.500.12799/8918",
 ("ECE2016_2P", "EM2022_2S"): "https://repositorio.minedu.gob.pe/handle/20.500.12799/8918",
 ("ECE2015_2P", "EVA2021_2S"): "https://umc.minedu.gob.pe/wp-content/uploads/2023/02/PPT-WEB-EVA.pdf",
}

def quality(a, b):
    s = {a["scope"], b["scope"]}
    if s == {"census"}: return "census-census"
    if "census" in s: return "census-sample"
    return "sample-sample"

# cohort = year of entry to 1st grade of primaria if on time
cohort_of = lambda c: c["year"] - c["grade_seq"] + 1
by_cohort = defaultdict(list)
for c in comp: by_cohort[cohort_of(c)].append(c)

rows = []
for coh, cs in sorted(by_cohort.items()):
    cs.sort(key=lambda c: (c["year"], c["grade_seq"]))
    chain = " > ".join(c["component_id"] for c in cs)
    for i, a in enumerate(cs):
        for b in cs[i+1:]:
            if b["year"] == a["year"]: continue
            rows.append(dict(cohort_entry_1P=coh, from_component=a["component_id"], to_component=b["component_id"],
                 years_apart=b["year"]-a["year"], from_scope=a["scope"], to_scope=b["scope"], linkage=quality(a, b),
                 period_break="yes" if (a["year"] < 2007) != (b["year"] < 2007) else "no",
                 documented_link=DOCUMENTED.get((a["component_id"], b["component_id"]), ""), full_chain=chain))

out = os.path.join(ROOT, "catalog", "cohorts.csv")
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(len(rows), "linked pairs")
for r in rows:
    if r["linkage"] == "census-census" or r["documented_link"]:
        print(r["cohort_entry_1P"], r["from_component"], "->", r["to_component"], r["linkage"], "DOC" if r["documented_link"] else "")
