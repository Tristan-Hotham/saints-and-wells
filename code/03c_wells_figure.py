"""Figure: Ireland's holy wells and churches by dedication (one Wikidata item per well). Writes ../blog/b_wells.png.
Run: python3 03c_wells_figure.py"""
import json, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
R = json.load(open(os.path.join(ROOT, "data", "results.json")))
rows = R["wells"]["ie_top"][:8][::-1]
BG, GOLD, INK, MUT = "#F5EDDC", "#A8780F", "#564D40", "#7A6F60"
plt.rcParams["font.family"] = ["Source Serif 4", "Source Serif Pro", "DejaVu Serif"]
fig, ax = plt.subplots(figsize=(7.6, 4.56), dpi=200); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
for i, r in enumerate(rows):
    w, c = r["share"] * 100, r["church_share"] * 100
    ax.barh(i + .19, w, height=.38, color=GOLD); ax.barh(i - .19, c, height=.38, color=INK)
    ax.text(w + .3, i + .19, f"{w:.0f}%", va="center", fontsize=10, color="#111")
    ax.text(c + .3, i - .19, f"{c:.1f}%", va="center", fontsize=8.5, color=MUT, family="monospace")
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r["key"] for r in rows], fontsize=10.5)
ax.set_xlim(0, 30); ax.set_xlabel("Share in Ireland (%)", color=MUT, family="monospace", fontsize=10)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.barh([0], [0], color=GOLD, label="Holy wells (named, one per Wikidata item)"); ax.barh([0], [0], color=INK, label="Churches (identified)")
ax.legend(loc="lower right", frameon=False, fontsize=9.5)
fig.tight_layout(); fig.savefig(os.path.join(ROOT, "blog", "b_wells.png"), facecolor=BG); plt.close(fig)
print("b_wells.png written")
