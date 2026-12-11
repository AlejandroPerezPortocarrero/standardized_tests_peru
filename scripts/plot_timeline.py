"""Draw man/figures/timeline.png: grade x year grid of national assessments
from catalog/components.csv and catalog/evaluations.csv."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
comp = list(csv.DictReader(open(os.path.join(ROOT, "catalog", "components.csv"), encoding="utf-8")))
ev = list(csv.DictReader(open(os.path.join(ROOT, "catalog", "evaluations.csv"), encoding="utf-8")))

years = sorted({int(r["year"]) for r in ev})
dead = {int(r["year"]) for r in ev if r["status"] in ("suspended", "cancelled")} - \
       {int(r["year"]) for r in ev if r["status"] == "applied"}
rows = ["2P", "4P", "6P", "2S", "3S", "4S", "5S", "4P EIB"]
COL = {"census": "#257de0", "sample": "#f47230", "sample_virtual": "#00b894"}
LET = {"census": "C", "sample": "M", "sample_virtual": "V"}
cells = {}
for c in comp:
    g = f"{c['grade']}{'P' if c['level'] == 'primaria' else 'S'}" + (" EIB" if c["modality"] == "EIB" else "")
    cells.setdefault((g, int(c["year"])), [])
    if c["scope"] not in cells[(g, int(c["year"]))]:
        cells[(g, int(c["year"]))].append(c["scope"])

fig, ax = plt.subplots(figsize=(12, 3.9), dpi=200)
gap = 0.06
for j, g in enumerate(rows):
    for i, y in enumerate(years):
        sc = cells.get((g, y))
        x0, y0 = i + gap, len(rows) - 1 - j + gap
        w = h = 1 - 2 * gap
        if sc:
            for k, s in enumerate(sorted(sc)):          # census first, then sample
                hk = h / len(sc)
                ax.add_patch(Rectangle((x0, y0 + h - (k + 1) * hk), w, hk, color=COL[s], lw=0))
            ax.text(i + 0.5, y0 + h / 2, "+".join(LET[s] for s in sorted(sc)),
                    ha="center", va="center", fontsize=7, color="white", fontweight="bold")
        elif y in dead:
            ax.add_patch(Rectangle((x0, y0), w, h, facecolor="#f2f2f2", edgecolor="#bdbdbd", hatch="////", lw=0))
        else:
            ax.add_patch(Rectangle((x0, y0), w, h, color="#f2f2f2", lw=0))
ax.axvline(years.index(2007), color="#666666", lw=1, ls=(0, (2, 2)))
ax.text(years.index(2007) - 0.15, len(rows) + 0.15, "Historic", ha="right", fontsize=7, color="#666666")
ax.text(years.index(2007) + 0.15, len(rows) + 0.15, "2007 onwards", ha="left", fontsize=7, color="#666666")
ax.set_xlim(0, len(years)); ax.set_ylim(0, len(rows) + 0.5)
ax.set_xticks([i + 0.5 for i in range(len(years))], [str(y) for y in years], fontsize=7, rotation=90, color="#191919")
ax.set_yticks([len(rows) - 1 - j + 0.5 for j in range(len(rows))], rows, fontsize=8, color="#191919")
ax.tick_params(length=0)
for s in ax.spines.values(): s.set_visible(False)
handles = [Rectangle((0, 0), 1, 1, color=COL["census"]), Rectangle((0, 0), 1, 1, color=COL["sample"]),
           Rectangle((0, 0), 1, 1, color=COL["sample_virtual"]),
           Rectangle((0, 0), 1, 1, facecolor="#f2f2f2", edgecolor="#bdbdbd", hatch="////")]
ax.legend(handles, ["Census (C)", "Sample (M)", "Virtual sample (V)", "Suspended or cancelled"],
          loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=4, frameon=False, fontsize=8)
ax.set_title("National learning assessments in Peru, by grade and year", fontsize=10, color="#191919", loc="left")
fig.tight_layout()
out = os.path.join(ROOT, "man", "figures", "timeline.png")
fig.savefig(out, facecolor="white"); print(out)
