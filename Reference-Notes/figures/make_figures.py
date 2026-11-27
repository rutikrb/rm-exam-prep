import os, random
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Ellipse, FancyArrowPatch, Rectangle, Polygon

OUT = os.path.dirname(os.path.abspath(__file__))
NAVY = "#1f3a5f"; TEAL = "#2a7f8e"; GOLD = "#c98a1b"; RED = "#b23a48"; GREY = "#555555"
L1 = "#e8eef6"; L2 = "#dff0f2"; L3 = "#fbf0d9"; L4 = "#f6e2e5"; WHITE = "#ffffff"
plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["font.size"] = 10

SCALE = 1.08
import matplotlib.axes as _axes
_orig_text = _axes.Axes.text
def _scaled_text(self, x, y, s, fontdict=None, **kw):
    fs = kw.pop("fontsize", None) or kw.pop("size", None) or plt.rcParams["font.size"]
    kw["fontsize"] = fs * SCALE
    return _orig_text(self, x, y, s, fontdict, **kw)
_axes.Axes.text = _scaled_text
_orig_title = _axes.Axes.set_title
def _scaled_title(self, label, *a, **kw):
    fs = kw.pop("fontsize", None) or plt.rcParams["font.size"]
    kw["fontsize"] = fs * SCALE
    return _orig_title(self, label, *a, **kw)
_axes.Axes.set_title = _scaled_title


def canvas(w, h, xlim=(0, 100), ylim=(0, 100)):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.axis("off"); ax.set_aspect("auto")
    return fig, ax


def box(ax, x, y, w, h, text, fc=L1, ec=NAVY, fs=9.5, bold=False, color="#111", lw=1.3, style="round,pad=0.4,rounding_size=1.6"):
    p = FancyBboxPatch((x, y), w, h, boxstyle=style, fc=fc, ec=ec, lw=lw)
    ax.add_patch(p)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs,
            fontweight="bold" if bold else "normal", color=color, linespacing=1.25)


def arrow(ax, x1, y1, x2, y2, color=NAVY, lw=1.6, style="-|>", ms=14, rad=0.0, ls="-"):
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=ms, color=color, lw=lw,
                        connectionstyle=f"arc3,rad={rad}", linestyle=ls, shrinkA=0, shrinkB=0)
    ax.add_patch(a)


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------- 1. Research process ----------
def fig_process():
    fig, ax = canvas(9, 2.6, (0, 100), (0, 30))
    steps = ["Problem\nand topic", "Literature\nreview", "Questions,\nobjectives,\nhypotheses", "Research\ndesign",
             "Sampling", "Data\ncollection", "Analysis", "Report"]
    n = len(steps); w = 10.2; gap = (100 - n * w) / (n + 1)
    for i, s in enumerate(steps):
        x = gap + i * (w + gap)
        box(ax, x, 9, w, 14, s, fc=L1 if i < 4 else L2, fs=8.2, bold=True, color=NAVY)
        if i < n - 1:
            arrow(ax, x + w + 0.3, 16, x + w + gap - 0.3, 16, ms=10, lw=1.3)
    arrow(ax, 88, 7.5, 12, 7.5, color=GOLD, ls="--", rad=-0.0, lw=1.2, ms=9)
    ax.text(50, 3.2, "findings often send the researcher back to an earlier stage", ha="center", fontsize=8.5, color=GOLD, style="italic")
    save(fig, "fig_1_1_process.png")


# ---------- 2. Narrowing funnel (problem to hypotheses) ----------
def funnel(ax, levels, x0=8, x1=92, ytop=95, ybot=8, colors=None, side_notes=None, fs=10):
    n = len(levels); h = (ytop - ybot) / n
    wtop, wbot = (x1 - x0), 26
    cx = (x0 + x1) / 2
    for i, lab in enumerate(levels):
        ya = ytop - i * h; yb = ya - h + 1.2
        wa = wtop - (wtop - wbot) * i / n; wb = wtop - (wtop - wbot) * (i + 1) / n
        poly = Polygon([(cx - wa / 2, ya), (cx + wa / 2, ya), (cx + wb / 2, yb), (cx - wb / 2, yb)], closed=True,
                       fc=(colors or [L1, L2, L3, L4, L1, L2])[i % 6], ec=NAVY, lw=1.2)
        ax.add_patch(poly)
        ax.text(cx, (ya + yb) / 2, lab, ha="center", va="center", fontsize=fs, fontweight="bold", color=NAVY, linespacing=1.2)
    return cx


def fig_funnel_problem():
    fig, ax = canvas(7.4, 4.6, (0, 100), (0, 100))
    levels = ["Broad area of interest\n(employee engagement)", "Gap found in the literature\n(hybrid work is under-studied)",
              "Research problem", "Research questions and aim", "Objectives", "Hypotheses"]
    funnel(ax, levels, x0=4, x1=96, ytop=98, ybot=2, fs=9)
    save(fig, "fig_3_1_funnel.png")


def fig_funnel_intro():
    fig, ax = canvas(7.4, 3.8, (0, 100), (0, 100))
    levels = ["Broad context", "What is known", "The gap", "Research question\nand aim", "Contribution and\nstructure of the paper"]
    funnel(ax, levels, x0=4, x1=96, ytop=98, ybot=2, colors=[L1, L2, L3, L4, L1], fs=9)
    save(fig, "fig_15_1_intro_funnel.png")


# ---------- 3. Variable roles ----------
def fig_variables():
    fig, ax = canvas(8.6, 4.3, (0, 100), (0, 62))
    box(ax, 4, 22, 20, 12, "Independent\nvariable (IV)", fc=L1, bold=True, color=NAVY)
    box(ax, 76, 22, 20, 12, "Dependent\nvariable (DV)", fc=L1, bold=True, color=NAVY)
    box(ax, 40, 3, 20, 11, "Mediator\n(how or why)", fc=L2, bold=True, color=NAVY)
    box(ax, 40, 48, 20, 11, "Moderator\n(when or for whom)", fc=L3, bold=True, color=NAVY)
    arrow(ax, 25.5, 28, 74.5, 28, lw=2.2)
    arrow(ax, 20, 20.5, 40, 10, lw=1.6)
    arrow(ax, 60.5, 10, 80, 20.5, lw=1.6)
    arrow(ax, 50, 47, 50, 29.5, color=GOLD, lw=2.0)
    ax.text(50, 36.5, "changes the strength\nof this arrow", ha="left", va="center", fontsize=8, color=GOLD, style="italic")
    ax.text(50, 31, "", fontsize=1)
    box(ax, 78, 47, 20, 11, "Control: held\nconstant", fc=WHITE, ec=GREY, fs=8.8)
    ax.text(78, 43, "", fontsize=1)
    box(ax, 2, 47, 22, 11, "Confounder: hidden,\naffects IV and DV", fc=L4, ec=RED, fs=8.8)
    arrow(ax, 13, 46, 13, 35.5, color=RED, lw=1.3, ls="--", ms=11)
    arrow(ax, 24.5, 52, 84, 36, color=RED, lw=1.3, ls="--", ms=11, rad=-0.18)
    save(fig, "fig_4_1_variables.png")


def fig_variable_examples():
    fig, axs = plt.subplots(1, 2, figsize=(9, 2.8))
    for a in axs:
        a.set_xlim(0, 100); a.set_ylim(0, 50); a.axis("off")
    a = axs[0]
    a.set_title("Mediation: wealth and lifespan", fontsize=10, color=NAVY, fontweight="bold")
    box(a, 1, 18, 24, 13, "Wealth", fc=L1, bold=True, color=NAVY)
    box(a, 37, 18, 26, 13, "Access to\nhealthcare", fc=L2, bold=True, color=NAVY, fs=9)
    box(a, 75, 18, 24, 13, "Lifespan", fc=L1, bold=True, color=NAVY)
    arrow(a, 26, 24.5, 36, 24.5); arrow(a, 64, 24.5, 74, 24.5)
    a.text(50, 8, "healthcare explains how wealth\naffects lifespan", ha="center", fontsize=8.5, color=GREY, style="italic")
    a = axs[1]
    a.set_title("Moderation: income and doctor visits", fontsize=10, color=NAVY, fontweight="bold")
    box(a, 1, 14, 28, 13, "Economic\nstatus", fc=L1, bold=True, color=NAVY, fs=9)
    box(a, 71, 14, 28, 13, "Doctor visits", fc=L1, bold=True, color=NAVY, fs=9)
    arrow(a, 30, 20.5, 70, 20.5)
    box(a, 29, 36, 42, 10, "Health insurance", fc=L3, bold=True, color=NAVY, fs=8.4)
    arrow(a, 50, 35.5, 50, 22, color=GOLD, lw=2)
    a.text(50, 5, "the effect of income is stronger\nwhen people lack insurance", ha="center", fontsize=8.5, color=GREY, style="italic")
    plt.tight_layout()
    save(fig, "fig_4_2_examples.png")


# ---------- 4. Scales of measurement ----------
def fig_scales():
    fig, ax = canvas(8.6, 3.3, (0, 100), (0, 40))
    data = [("Nominal", "labels only", "blood group", L1), ("Ordinal", "+ order", "poor to excellent", L2),
            ("Interval", "+ equal gaps", "temperature in \u00b0C", L3), ("Ratio", "+ true zero", "income, age, weight", L4)]
    for i, (nm, add, ex, c) in enumerate(data):
        x = 3 + i * 24
        h = 10 + i * 6
        ax.add_patch(Rectangle((x, 5), 21, h, fc=c, ec=NAVY, lw=1.3))
        ax.text(x + 10.5, 5 + h - 3, nm, ha="center", fontsize=10.5, fontweight="bold", color=NAVY)
        ax.text(x + 10.5, 5 + h - 8, add, ha="center", fontsize=8.8, color="#111")
        ax.text(x + 10.5, 5 + h - 12.5 if h > 14 else 6.3, ex, ha="center", fontsize=8, color=GREY, style="italic")
    ax.text(50, 37, "Each scale keeps the properties of the one before and adds one", ha="center", fontsize=9, color=NAVY)
    save(fig, "fig_5_1_scales.png")


# ---------- 5. Reliability vs validity targets ----------
def fig_targets():
    fig, axs = plt.subplots(1, 4, figsize=(9, 2.7))
    cases = [("Reliable and valid", [(0.05, 0.03), (-0.06, 0.05), (0.02, -0.07), (-0.03, -0.02), (0.07, -0.02)]),
             ("Reliable, not valid", [(0.55 + dx, 0.45 + dy) for dx, dy in [(0.03, 0.02), (-0.04, 0.04), (0.02, -0.05), (-0.03, -0.02), (0.05, 0.0)]]),
             ("Valid, not reliable", [(-0.5, 0.45), (0.45, -0.5), (0.1, 0.55), (-0.45, -0.35), (0.5, 0.35)]),
             ("Neither", [(-0.6, 0.4), (0.7, 0.2), (0.3, -0.7), (-0.2, 0.75), (0.5, 0.6)])]
    for a, (title, pts) in zip(axs, cases):
        a.set_xlim(-1, 1); a.set_ylim(-1, 1); a.set_aspect("equal"); a.axis("off")
        for r, c in [(1.0, "#f3f5f9"), (0.7, "#dde4ee"), (0.4, "#c2cfe0"), (0.15, RED)]:
            a.add_patch(Circle((0, 0), r, fc=c, ec=NAVY, lw=0.8))
        a.scatter([p[0] for p in pts], [p[1] for p in pts], s=22, color=NAVY, zorder=5)
        a.set_title(title, fontsize=8.8, color=NAVY, fontweight="bold")
    fig.text(0.5, -0.02, "Bullseye = what you intend to measure. Tight cluster = consistent (reliable). Cluster on the bullseye = accurate (valid).",
             ha="center", fontsize=8, color=GREY, style="italic")
    plt.tight_layout()
    save(fig, "fig_5_2_targets.png")


# ---------- 6. Review types tree ----------
def fig_review_types():
    fig, ax = canvas(9, 3.6, (0, 100), (0, 46))
    box(ax, 38, 38, 24, 7, "Systematic review", fc=L1, bold=True, color=NAVY)
    for x, t in [(5, "Domain-based"), (38, "Theory-based"), (71, "Method-based")]:
        box(ax, x, 24, 24, 7, t, fc=L2, bold=True, color=NAVY)
        arrow(ax, 50, 37, x + 12, 32, ms=10, lw=1.2)
    ax.text(17, 20, "a field or problem area", ha="center", fontsize=8, color=GREY, style="italic")
    ax.text(50, 20, "theories and frameworks", ha="center", fontsize=8, color=GREY, style="italic")
    ax.text(83, 20, "methods and techniques", ha="center", fontsize=8, color=GREY, style="italic")
    for i, t in enumerate(["Structured", "Framework-\nbased", "Bibliometric", "Hybrid"]):
        x = 1 + i * 12.2
        box(ax, x, 3, 11, 9, t, fc=L3, fs=8, bold=False)
        arrow(ax, 17, 23.3, x + 5.5, 12.6, ms=8, lw=0.9, color=GREY)
    ax.text(25, 0, "domain-based reviews by process", ha="center", fontsize=7.5, color=GREY, style="italic")
    save(fig, "fig_7_1_review_types.png")


# ---------- 7. PRISMA-style flow ----------
def fig_prisma():
    fig, ax = canvas(7.6, 5.0, (0, 100), (0, 100))
    stages = [("Identification", "Records identified in databases\n(Scopus, Web of Science, ProQuest, PubMed)"),
              ("Screening", "Duplicates removed: 275 articles remain.\nTitles and abstracts screened by three coders"),
              ("Eligibility", "Full texts assessed against inclusion\ncriteria and quality score (minimum 2 of 3)"),
              ("Included", "81 articles from 64 journals\nincluded in the synthesis")]
    for i, (s, t) in enumerate(stages):
        y = 78 - i * 25
        box(ax, 1.5, y, 19.5, 16, s, fc=L1, bold=True, color=NAVY, fs=8.2)
        box(ax, 25, y, 51, 16, t, fc=L2 if i < 3 else L3, fs=7.8)
        if i < 3:
            arrow(ax, 50, y - 0.5, 50, y - 8.5, ms=11)
    box(ax, 80, 53, 19, 16, "Excluded at\neach stage,\nwith reasons", fc=L4, ec=RED, fs=8.2)
    box(ax, 80, 28, 19, 16, "Excluded at\neach stage,\nwith reasons", fc=L4, ec=RED, fs=8.2)
    arrow(ax, 76.5, 62, 79.5, 62, color=RED, ms=9); arrow(ax, 76.5, 37, 79.5, 37, color=RED, ms=9)
    save(fig, "fig_7_2_prisma.png")


# ---------- 8. Research onion ----------
def fig_onion():
    fig, ax = plt.subplots(figsize=(9.2, 6.0))
    ax.set_xlim(-10.5, 24); ax.set_ylim(-10, 10); ax.set_aspect("equal"); ax.axis("off")
    layers = [("Research philosophy", 9.6, "#fbe9e2"), ("Approach", 8.0, "#fde4d0"), ("Methodological choice", 6.4, "#e6f2d0"),
              ("Strategy", 4.8, "#d9ecc0"), ("Time horizon", 3.2, "#cfe7e0"), ("Data collection\nand analysis", 1.7, "#eef2f7")]
    for nm, r, c in layers:
        ax.add_patch(Circle((0, 0), r, fc=c, ec="#a33", lw=1.1))
    for nm, r, c in layers[:-1]:
        ax.text(0, r - 0.8, nm, ha="center", va="center", fontsize=8.8, fontweight="bold", color=NAVY)
    ax.text(0, 0, layers[-1][0], ha="center", va="center", fontsize=8.8, fontweight="bold", color=NAVY)
    rows = [("Philosophy", "Positivism, critical realism, interpretivism,\npostmodernism, pragmatism"),
            ("Approach", "Deduction, induction, abduction"),
            ("Methodological choice", "Mono method (quantitative or qualitative),\nmulti-method, mixed methods"),
            ("Strategy", "Experiment, survey, archival research, case study,\nethnography, action research, grounded theory, narrative inquiry"),
            ("Time horizon", "Cross-sectional, longitudinal"),
            ("Techniques and procedures", "Data collection and data analysis")]
    y = 8.4
    for nm, t in rows:
        ax.text(11, y, nm, fontsize=9, fontweight="bold", color=NAVY, va="top")
        ax.text(11, y - 0.8, t, fontsize=8.2, color="#222", va="top", linespacing=1.25)
        y -= 3.0
    ax.annotate("", xy=(0.2, -9.9), xytext=(0.2, 9.9), arrowprops=dict(arrowstyle="<|-|>", color=GOLD, lw=0))
    ax.text(-10.3, 9.7, "Work from the outside in:\neach layer must fit the one outside it", fontsize=8.2, color=GOLD, style="italic", va="top")
    save(fig, "fig_8_1_onion.png")


# ---------- 9. Philosophy spectrum ----------
def fig_spectrum():
    fig, ax = canvas(9, 3.0, (0, 100), (0, 36))
    ax.add_patch(FancyArrowPatch((4, 18), (96, 18), arrowstyle="<|-|>", mutation_scale=16, color=NAVY, lw=2))
    ax.text(4, 31, "OBJECTIVISM", fontsize=9.5, fontweight="bold", color=NAVY, ha="left")
    ax.text(96, 31, "SUBJECTIVISM", fontsize=9.5, fontweight="bold", color=NAVY, ha="right")
    ax.text(4, 27.5, "one external reality, facts, numbers,\nvalue-free", fontsize=7.8, color=GREY, ha="left", va="top", style="italic")
    ax.text(96, 27.5, "constructed realities, meanings,\nvalue-bound", fontsize=7.8, color=GREY, ha="right", va="top", style="italic")
    pos = [(10, "Positivism", L1), (30, "Critical\nrealism", L2), (50, "Pragmatism", L3), (70, "Interpretivism", L2), (90, "Postmodernism", L4)]
    for x, t, c in pos:
        ax.add_patch(Circle((x, 18), 1.3, fc=NAVY, ec=NAVY))
        box(ax, x - 9.5, 4, 19, 8, t, fc=c, bold=True, color=NAVY, fs=8.6)
        ax.plot([x, x], [16.5, 12.8], color=GREY, lw=0.9)
    ax.text(50, 0, "Approximate positions. Pragmatism is driven by the problem and spans both ends.", ha="center", fontsize=7.8, color=GREY, style="italic")
    save(fig, "fig_8_2_spectrum.png")


# ---------- 10. Approaches ----------
def fig_approaches():
    fig, ax = canvas(9.2, 5.2, (0, 100), (0, 76))
    # Deduction
    ax.text(2, 72, "Deduction (theory to data)", fontsize=10, fontweight="bold", color=NAVY)
    for i, t in enumerate(["Theory", "Hypotheses", "Collect\ndata", "Test", "Confirm or\nrevise theory"]):
        x = 2 + i * 19.5
        box(ax, x, 56, 16, 11, t, fc=L1, fs=8.6, bold=True, color=NAVY)
        if i < 4: arrow(ax, x + 16.4, 61.5, x + 19.1, 61.5, ms=9, lw=1.2)
    # Induction
    ax.text(2, 48, "Induction (data to theory)", fontsize=10, fontweight="bold", color=NAVY)
    for i, t in enumerate(["Collect\ndata", "Identify\npatterns and\nthemes", "Build a\nframework", "Tentative\ntheory"]):
        x = 2 + i * 24
        box(ax, x, 31, 20, 11, t, fc=L2, fs=8.6, bold=True, color=NAVY)
        if i < 3: arrow(ax, x + 20.4, 36.5, x + 23.6, 36.5, ms=9, lw=1.2)
    # Abduction
    ax.text(2, 24, "Abduction (moves between the two)", fontsize=10, fontweight="bold", color=NAVY)
    for i, t in enumerate(["Surprising\nobservation", "Plausible\nexplanation", "Framework", "Test with\nfurther data"]):
        x = 2 + i * 24
        box(ax, x, 7, 20, 11, t, fc=L3, fs=8.6, bold=True, color=NAVY)
        if i < 3: arrow(ax, x + 20.4, 12.5, x + 23.6, 12.5, ms=9, lw=1.2)
    arrow(ax, 87, 6.2, 14, 6.2, color=GOLD, ls="--", ms=9, lw=1.1, rad=0.0)
    ax.text(50, 2.6, "revise and repeat", ha="center", fontsize=8, color=GOLD, style="italic")
    save(fig, "fig_9_1_approaches.png")


# ---------- 11. Mixed methods ----------
def fig_mixed():
    fig, ax = canvas(9.2, 4.2, (0, 100), (0, 58))
    ql = dict(fc=L2, bold=True, color=NAVY, fs=8.6); qn = dict(fc=L1, bold=True, color=NAVY, fs=8.6)
    ax.text(2, 54, "Sequential exploratory", fontsize=9.5, fontweight="bold", color=NAVY)
    box(ax, 2, 40, 18, 9, "QUAL\ndata", **ql); box(ax, 28, 40, 18, 9, "Develop\ninstrument", fc=WHITE, fs=8.4)
    box(ax, 54, 40, 18, 9, "QUAN\ndata", **qn); arrow(ax, 20.6, 44.5, 27.4, 44.5, ms=9); arrow(ax, 46.6, 44.5, 53.4, 44.5, ms=9)
    ax.text(76, 44.5, "new topic: build first,\nthen test", fontsize=8, color=GREY, style="italic", va="center")
    ax.text(2, 34, "Sequential explanatory", fontsize=9.5, fontweight="bold", color=NAVY)
    box(ax, 2, 20, 18, 9, "QUAN\ndata", **qn); box(ax, 28, 20, 18, 9, "Unclear or\nsurprising\nresult", fc=WHITE, fs=8)
    box(ax, 54, 20, 18, 9, "QUAL\ndata", **ql); arrow(ax, 20.6, 24.5, 27.4, 24.5, ms=9); arrow(ax, 46.6, 24.5, 53.4, 24.5, ms=9)
    ax.text(76, 24.5, "explain the numbers", fontsize=8, color=GREY, style="italic", va="center")
    ax.text(2, 14, "Concurrent (triangulation)", fontsize=9.5, fontweight="bold", color=NAVY)
    box(ax, 2, 1, 18, 9, "QUAN\ndata", **qn); box(ax, 28, 1, 18, 9, "QUAL\ndata", **ql)
    box(ax, 54, 1, 18, 9, "Compare and\nintegrate", fc=WHITE, fs=8.4)
    arrow(ax, 20.6, 5.5, 53.4, 7, ms=9, rad=0.15); arrow(ax, 46.6, 5.5, 53.4, 5.5, ms=9)
    ax.text(76, 5.5, "same phase, results\ncorroborate each other", fontsize=8, color=GREY, style="italic", va="center")
    save(fig, "fig_10_1_mixed.png")


# ---------- 12. Population to sample ----------
def fig_population():
    fig, ax = canvas(7.4, 4.6, (0, 100), (0, 66))
    for (w, h, c, t, ty) in [(96, 62, L1, "Population", 60), (72, 46, L2, "Target population", 52), (50, 30, L3, "Sampling frame", 44.5), (26, 14, L4, "Sample", 37.5)]:
        ax.add_patch(Ellipse((50, 33), w, h, fc=c, ec=NAVY, lw=1.3))
        ax.text(50, ty - (0 if t != "Sample" else 4), t, ha="center", fontsize=9.5, fontweight="bold", color=NAVY)
    ax.text(50, 33, "", fontsize=1)
    ax.text(50, 28.5, "the cases actually\nselected and studied", ha="center", fontsize=7.8, color=GREY, style="italic")
    ax.text(50, 3.5, "Each step narrows the group. The census would study the whole population.", ha="center", fontsize=8, color=GREY, style="italic")
    ax.text(77, 55, "everyone of interest", fontsize=7.8, color=GREY, style="italic")
    ax.text(77, 47, "the part you target", fontsize=7.8, color=GREY, style="italic")
    ax.text(77, 39, "the list you draw from", fontsize=7.8, color=GREY, style="italic")
    save(fig, "fig_12_1_population.png")


# ---------- 13. Sampling tree ----------
def fig_sampling_tree():
    fig, ax = canvas(9.2, 4.2, (0, 100), (0, 50))
    box(ax, 40, 42, 20, 6, "Sampling techniques", fc=L1, bold=True, color=NAVY)
    box(ax, 12, 30, 24, 6, "Probability", fc=L2, bold=True, color=NAVY)
    box(ax, 64, 30, 24, 6, "Non-probability", fc=L3, bold=True, color=NAVY)
    arrow(ax, 45, 41.3, 26, 36.7, ms=10, lw=1.2); arrow(ax, 55, 41.3, 74, 36.7, ms=10, lw=1.2)
    for i, t in enumerate(["Simple\nrandom", "Systematic", "Stratified", "Cluster", "Multi-stage"]):
        x = 0.5 + i * 8.2
        box(ax, x, 12, 7.6, 9, t, fc=WHITE, fs=7.2, ec=NAVY)
        arrow(ax, 24, 29.3, x + 3.8, 21.8, ms=7, lw=0.8, color=GREY)
    for i, t in enumerate(["Quota", "Purposive", "Snowball", "Self-\nselection", "Convenience"]):
        x = 53.5 + i * 9.2
        box(ax, x, 12, 8.4, 9, t, fc=WHITE, fs=7.2, ec=NAVY)
        arrow(ax, 76, 29.3, x + 4.2, 21.8, ms=7, lw=0.8, color=GREY)
    ax.text(21, 6, "known chance of selection;\nstatistical inference possible", ha="center", fontsize=8, color=GREY, style="italic")
    ax.text(76, 6, "chance of selection unknown;\ngeneralise on logical grounds", ha="center", fontsize=8, color=GREY, style="italic")
    save(fig, "fig_12_2_sampling_tree.png")


# ---------- 14. Probability sampling illustrated ----------
def fig_sampling_dots():
    random.seed(7)
    fig, axs = plt.subplots(1, 4, figsize=(9.4, 2.9))
    N = 8
    pts = [(i, j) for i in range(N) for j in range(N)]
    def base(a, title):
        a.set_xlim(-0.8, N - 0.2); a.set_ylim(-0.8, N - 0.2); a.set_aspect("equal"); a.axis("off")
        a.set_title(title, fontsize=9, fontweight="bold", color=NAVY)
    # simple random
    a = axs[0]; base(a, "Simple random")
    sel = set(random.sample(pts, 12))
    for p in pts: a.scatter(*p, s=26, color=RED if p in sel else "#c8d0dc", zorder=3)
    # systematic
    a = axs[1]; base(a, "Systematic (every 5th)")
    sel = set(pts[2::5])
    for p in pts: a.scatter(*p, s=26, color=RED if p in sel else "#c8d0dc", zorder=3)
    # stratified: 4 column bands
    a = axs[2]; base(a, "Stratified")
    cols = [L1, L2, L3, L4]; sel = set()
    for k in range(4):
        band = [p for p in pts if k * 2 <= p[0] < k * 2 + 2]
        sel |= set(random.sample(band, 3))
        a.add_patch(Rectangle((k * 2 - 0.5, -0.6), 2, N - 0.2, fc=cols[k], ec="none", zorder=0))
    for p in pts: a.scatter(*p, s=26, color=RED if p in sel else "#9aa6b8", zorder=3)
    # cluster: 3 of 8 blocks (2x4? use 4 blocks of 4x4)
    a = axs[3]; base(a, "Cluster")
    blocks = [(0, 0), (4, 0), (0, 4), (4, 4)]; chosen = {1, 2}
    for bi, (bx, by) in enumerate(blocks):
        a.add_patch(Rectangle((bx - 0.5, by - 0.5), 4, 4, fc=L3 if bi in chosen else "none", ec=NAVY, lw=1.1, zorder=0))
    for p in pts:
        bi = (0 if p[0] < 4 else 1) + (0 if p[1] < 4 else 2)
        a.scatter(*p, s=26, color=RED if bi in chosen else "#c8d0dc", zorder=3)
    fig.text(0.5, -0.03, "Red dots are the cases selected. In stratified sampling every stratum is represented; in cluster sampling whole groups are taken.",
             ha="center", fontsize=8, color=GREY, style="italic")
    plt.tight_layout()
    save(fig, "fig_12_3_sampling_dots.png")


# ---------- 15. Questionnaire steps ----------
def fig_questionnaire_steps():
    fig, ax = canvas(9.2, 3.0, (0, 100), (0, 34))
    steps = ["Define\nobjectives", "Identify\nrespondents", "List the\ndata needed", "Write\nquestions", "Order and\nlay out", "Pilot\ntest", "Deliver\nand collect"]
    n = len(steps); w = 11.4; gap = (100 - n * w) / (n + 1)
    for i, s in enumerate(steps):
        x = gap + i * (w + gap)
        box(ax, x, 12, w, 14, s, fc=L1 if i != 5 else L3, fs=7.2, bold=True, color=NAVY)
        if i < n - 1: arrow(ax, x + w + 0.3, 19, x + w + gap - 0.3, 19, ms=9, lw=1.2)
    arrow(ax, 56, 10.5, 41, 10.5, color=GOLD, ls="--", ms=9, lw=1.1)
    ax.text(48.5, 6.2, "revise after the pilot", ha="center", fontsize=8, color=GOLD, style="italic")
    save(fig, "fig_13_1_questionnaire_steps.png")


# ---------- 16. Scale examples ----------
def fig_scale_examples():
    fig, ax = canvas(8.6, 5.0, (0, 100), (0, 80))
    ax.text(2, 76, "Likert scale", fontsize=10, fontweight="bold", color=NAVY)
    ax.text(2, 70.5, "Online payments are convenient.", fontsize=9, style="italic")
    labs = ["Strongly\ndisagree", "Disagree", "Neutral", "Agree", "Strongly\nagree"]
    for i, t in enumerate(labs):
        x = 12 + i * 18
        ax.add_patch(Rectangle((x - 1.6, 59.5), 3.2, 4.8, fc="white", ec=NAVY, lw=1.2))
        ax.text(x, 55, t, ha="center", va="top", fontsize=8)
    ax.text(2, 44, "Semantic differential", fontsize=10, fontweight="bold", color=NAVY)
    pairs = [("Unreliable", "Reliable"), ("Expensive", "Affordable"), ("Unsafe", "Safe")]
    for k, (l, r) in enumerate(pairs):
        y = 37 - k * 7.2
        ax.text(2, y, l, fontsize=8.6, va="center")
        for i in range(5):
            ax.add_patch(Rectangle((30 + i * 9.5 - 1.6, y - 2.4), 3.2, 4.8, fc="white", ec=NAVY, lw=1.2))
        ax.text(98, y, r, fontsize=8.6, va="center", ha="right")
    ax.text(2, 12, "Importance-satisfaction grid", fontsize=10, fontweight="bold", color=NAVY)
    ax.text(2, 6.2, "Attribute: ease of use    Importance 1 2 3 4 5    Satisfaction 1 2 3 4 5", fontsize=8.6, family="DejaVu Sans")
    ax.text(2, 1.5, "(rated twice; the gap shows where improvement matters most)", fontsize=8, color=GREY, style="italic")
    save(fig, "fig_13_2_scales.png")


# ---------- 17. Gantt ----------
def fig_gantt():
    fig, ax = plt.subplots(figsize=(8.6, 3.5))
    tasks = [("Literature review", 0, 6), ("Refine questions and design", 3, 3), ("Draft questionnaire", 5, 2), ("Pilot test and revise", 7, 2),
             ("Main data collection", 9, 4), ("Data analysis", 12, 3), ("Write up findings", 14, 4), ("Revise and submit", 17, 2)]
    for i, (t, s, d) in enumerate(tasks):
        ax.barh(len(tasks) - 1 - i, d, left=s, color=TEAL if i % 2 == 0 else NAVY, height=0.55)
    ax.set_yticks(range(len(tasks))); ax.set_yticklabels([t for t, _, _ in tasks][::-1], fontsize=8.6)
    ax.set_xticks(range(0, 20, 2)); ax.set_xticklabels([f"M{m+1}" for m in range(0, 20, 2)], fontsize=8)
    ax.set_xlim(0, 19.5); ax.grid(axis="x", color="#ddd"); ax.set_axisbelow(True)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.set_title("Example project timescale (months). Pilot revisions come before the main data collection.", fontsize=8.8, color=NAVY, loc="left")
    save(fig, "fig_14_1_gantt.png")


# ---------- 18. Publication process ----------
def fig_publication():
    fig, ax = canvas(9.2, 3.6, (0, 100), (0, 44))
    box(ax, 1, 28, 14, 10, "Choose\njournal", fc=L1, fs=8.4, bold=True, color=NAVY)
    box(ax, 19, 28, 14, 10, "Submit\nmanuscript", fc=L1, fs=8.4, bold=True, color=NAVY)
    box(ax, 37, 28, 14, 10, "Editor\nscreening", fc=L2, fs=8.4, bold=True, color=NAVY)
    box(ax, 55, 28, 14, 10, "Peer\nreview", fc=L2, fs=8.4, bold=True, color=NAVY)
    box(ax, 73, 28, 14, 10, "Decision", fc=L3, fs=8.4, bold=True, color=NAVY)
    for x in (15.4, 33.4, 51.4, 69.4): arrow(ax, x, 33, x + 3.2, 33, ms=9, lw=1.2)
    arrow(ax, 87.4, 33, 91, 33, ms=9, lw=1.2)
    ax.text(95.5, 33, "", fontsize=1)
    box(ax, 90, 28, 9.5, 10, "Accept", fc=L2, fs=8.4, bold=True, color=NAVY)
    box(ax, 66, 8, 20, 10, "Revise and reply to\nevery comment", fc=L4, ec=RED, fs=8.2)
    arrow(ax, 80, 27.2, 78, 18.8, color=RED, ms=9, lw=1.2)
    arrow(ax, 70, 18.8, 66, 27.2, color=RED, ms=9, lw=1.2, rad=0.0)
    ax.text(88, 13, "minor or major\nrevision", fontsize=8, color=RED, style="italic", va="center")
    box(ax, 38, 8, 20, 10, "Reject: improve and\nresubmit elsewhere", fc=WHITE, ec=GREY, fs=8.2)
    arrow(ax, 44, 27.2, 46, 18.8, color=GREY, ms=9, lw=1.0, ls="--")
    arrow(ax, 78, 27.2, 58.5, 17, color=GREY, ms=9, lw=1.0, ls="--", rad=0.1)
    ax.text(2, 12, "Desk rejection can happen at screening;\nrejection after review is the most common outcome.", fontsize=8, color=GREY, style="italic", va="center")
    save(fig, "fig_15_2_publication.png")



# ===== revised versions (override earlier definitions) =====
def fig_process():
    fig, ax = canvas(9.6, 2.6, (0, 100), (0, 30))
    steps = ["Problem\nand topic", "Literature\nreview", "Questions,\nobjectives,\nhypotheses", "Research\ndesign",
             "Sampling", "Data\ncollection", "Analysis", "Report"]
    n = len(steps); w = 10.6; gap = (100 - n * w) / (n + 1)
    for i, s_ in enumerate(steps):
        x = gap + i * (w + gap)
        box(ax, x, 9, w, 14, s_, fc=L1 if i < 4 else L2, fs=7.6, bold=True, color=NAVY)
        if i < n - 1:
            arrow(ax, x + w + 0.3, 16, x + w + gap - 0.3, 16, ms=9, lw=1.2)
    arrow(ax, 88, 7.5, 12, 7.5, color=GOLD, ls="--", lw=1.2, ms=9)
    ax.text(50, 3.2, "findings often send the researcher back to an earlier stage", ha="center", fontsize=8.5, color=GOLD, style="italic")
    save(fig, "fig_1_1_process.png")


def fig_variables():
    fig = plt.figure(figsize=(10, 4.2))
    gs = fig.add_gridspec(1, 2, width_ratios=[2.1, 1], wspace=0.04)
    ax = fig.add_subplot(gs[0]); ax.set_xlim(0, 100); ax.set_ylim(0, 66); ax.axis("off")
    ax.text(0, 64, "Roles on the causal path", fontsize=9.5, fontweight="bold", color=NAVY, va="top")
    box(ax, 1.5, 24, 22, 12, "Independent\nvariable (IV)", fc=L1, bold=True, color=NAVY, fs=9)
    box(ax, 76.5, 24, 22, 12, "Dependent\nvariable (DV)", fc=L1, bold=True, color=NAVY, fs=9)
    box(ax, 38, 2, 24, 11, "Mediator\n(how or why)", fc=L2, bold=True, color=NAVY)
    box(ax, 31, 47, 38, 11, "Moderator\n(when or for whom)", fc=L3, bold=True, color=NAVY, fs=9)
    arrow(ax, 23.5, 30, 76.5, 30, lw=2.2)
    arrow(ax, 17, 22.5, 39, 11.5, lw=1.6)
    arrow(ax, 61, 11.5, 83, 22.5, lw=1.6)
    arrow(ax, 50, 46, 50, 31.5, color=GOLD, lw=2.0)
    ax.text(52.5, 39, "changes the strength\nof this arrow", ha="left", va="center", fontsize=8, color=GOLD, style="italic")
    bx = fig.add_subplot(gs[1]); bx.set_xlim(0, 100); bx.set_ylim(0, 66); bx.axis("off")
    bx.text(0, 64, "Hidden and held variables", fontsize=9.5, fontweight="bold", color=NAVY, va="top")
    box(bx, 15, 44, 70, 12, "Confounder\n(unmeasured)", fc=L4, ec=RED, fs=9, bold=True, color=NAVY)
    box(bx, 2, 20, 30, 10, "IV", fc=L1, fs=9, bold=True, color=NAVY)
    box(bx, 68, 20, 30, 10, "DV", fc=L1, fs=9, bold=True, color=NAVY)
    arrow(bx, 30, 43.5, 17, 31.5, color=RED, ls="--", lw=1.4, ms=11)
    arrow(bx, 70, 43.5, 83, 31.5, color=RED, ls="--", lw=1.4, ms=11)
    arrow(bx, 33, 25, 67, 25, color=GREY, ls=":", lw=1.4, ms=10)
    bx.text(50, 29, "apparent link", ha="center", fontsize=7.8, color=GREY, style="italic")
    box(bx, 3, 2, 94, 11, "Control: measured\nand held constant", fc=WHITE, ec=GREY, fs=8.2)
    save(fig, "fig_4_1_variables.png")


def fig_scales():
    fig, ax = canvas(8.6, 3.4, (0, 100), (0, 44))
    data = [("Nominal", "labels only", "blood group", L1), ("Ordinal", "+ order", "poor to excellent", L2),
            ("Interval", "+ equal gaps", "temperature in \u00b0C", L3), ("Ratio", "+ true zero", "income, age, weight", L4)]
    for i, (nm, add, ex, c) in enumerate(data):
        x = 3 + i * 24
        h = 17 + i * 6
        ax.add_patch(Rectangle((x, 3), 21, h, fc=c, ec=NAVY, lw=1.3))
        ax.text(x + 10.5, 3 + h - 3.2, nm, ha="center", fontsize=10.5, fontweight="bold", color=NAVY)
        ax.text(x + 10.5, 3 + h - 8.6, add, ha="center", fontsize=8.8, color="#111")
        ax.text(x + 10.5, 3 + h - 13.4, ex, ha="center", fontsize=7.2, color=GREY, style="italic")
    ax.text(50, 41, "Each scale keeps the properties of the one before and adds one", ha="center", fontsize=9, color=NAVY)
    save(fig, "fig_5_1_scales.png")


def fig_onion():
    fig, ax = plt.subplots(figsize=(9.8, 6.2))
    ax.set_xlim(-11, 26); ax.set_ylim(-11, 11); ax.set_aspect("equal"); ax.axis("off")
    layers = [("Research philosophy", 10.0, "#fbe9e2"), ("Approach", 8.3, "#fde4d0"), ("Methodological choice", 6.6, "#e6f2d0"),
              ("Strategy", 4.9, "#d9ecc0"), ("Time horizon", 3.4, "#cfe7e0"), ("Data collection\nand analysis", 1.9, "#eef2f7")]
    for nm, r, c in layers:
        ax.add_patch(Circle((0, 0), r, fc=c, ec="#a33", lw=1.1))
    for nm, r, c in layers[:-1]:
        ax.text(0, r - 0.8, nm, ha="center", va="center", fontsize=8, fontweight="bold", color=NAVY)
    ax.text(0, 0, layers[-1][0], ha="center", va="center", fontsize=7.0, fontweight="bold", color=NAVY)
    rows = [("Philosophy", "Positivism, critical realism, interpretivism,\npostmodernism, pragmatism"),
            ("Approach", "Deduction, induction, abduction"),
            ("Methodological choice", "Mono method (quantitative or qualitative),\nmulti-method, mixed methods"),
            ("Strategy", "Experiment, survey, archival research, case study,\nethnography, action research, grounded theory,\nnarrative inquiry"),
            ("Time horizon", "Cross-sectional, longitudinal"),
            ("Techniques and procedures", "Data collection and data analysis")]
    y = 10.2
    for nm, t in rows:
        ax.text(11.5, y, nm, fontsize=9, fontweight="bold", color=NAVY, va="top")
        ax.text(11.5, y - 0.9, t, fontsize=8.2, color="#222", va="top", linespacing=1.25)
        y -= 3.2 if "\n" not in t or t.count("\n") == 1 else 3.9
    ax.text(11.5, -9.6, "Work from the outside in: each layer must fit the one outside it.", fontsize=8.4, color=GOLD, style="italic", va="center")
    save(fig, "fig_8_1_onion.png")


def fig_mixed():
    fig, ax = canvas(9.2, 4.6, (0, 100), (0, 64))
    ql = dict(fc=L2, bold=True, color=NAVY, fs=8.6); qn = dict(fc=L1, bold=True, color=NAVY, fs=8.6)
    ax.text(2, 61, "Sequential exploratory", fontsize=9.5, fontweight="bold", color=NAVY)
    box(ax, 2, 47, 18, 9, "QUAL\ndata", **ql); box(ax, 28, 47, 18, 9, "Develop\ninstrument", fc=WHITE, fs=8.4)
    box(ax, 54, 47, 18, 9, "QUAN\ndata", **qn); arrow(ax, 20.6, 51.5, 27.4, 51.5, ms=9); arrow(ax, 46.6, 51.5, 53.4, 51.5, ms=9)
    ax.text(76, 51.5, "new topic: build first,\nthen test", fontsize=8, color=GREY, style="italic", va="center")
    ax.text(2, 41, "Sequential explanatory", fontsize=9.5, fontweight="bold", color=NAVY)
    box(ax, 2, 27, 18, 9, "QUAN\ndata", **qn); box(ax, 28, 27, 18, 9, "Unclear or\nsurprising\nresult", fc=WHITE, fs=8)
    box(ax, 54, 27, 18, 9, "QUAL\ndata", **ql); arrow(ax, 20.6, 31.5, 27.4, 31.5, ms=9); arrow(ax, 46.6, 31.5, 53.4, 31.5, ms=9)
    ax.text(76, 31.5, "explain the numbers", fontsize=8, color=GREY, style="italic", va="center")
    ax.text(2, 21, "Concurrent (triangulation)", fontsize=9.5, fontweight="bold", color=NAVY)
    box(ax, 2, 10.5, 18, 7.5, "QUAN data", **qn); box(ax, 2, 0.5, 18, 7.5, "QUAL data", **ql)
    box(ax, 40, 4.5, 22, 9.5, "Compare and\nintegrate", fc=WHITE, fs=8.4)
    arrow(ax, 20.8, 14.2, 39.2, 10.6, ms=9); arrow(ax, 20.8, 4.5, 39.2, 8.0, ms=9)
    ax.text(66, 9, "same phase; results\ncorroborate each other", fontsize=8, color=GREY, style="italic", va="center")
    save(fig, "fig_10_1_mixed.png")


def fig_population():
    fig, ax = canvas(7.6, 4.8, (0, 100), (0, 72))
    ax.add_patch(Ellipse((50, 38), 96, 64, fc=L1, ec=NAVY, lw=1.3))
    ax.add_patch(Ellipse((50, 38), 74, 48, fc=L2, ec=NAVY, lw=1.3))
    ax.add_patch(Ellipse((50, 38), 52, 32, fc=L3, ec=NAVY, lw=1.3))
    ax.add_patch(Ellipse((50, 38), 28, 15, fc=L4, ec=NAVY, lw=1.3))
    ax.text(50, 66.3, "Population (everyone of interest)", ha="center", va="center", fontsize=8.6, fontweight="bold", color=NAVY)
    ax.text(50, 58.3, "Target population\n(the part you target)", ha="center", va="center", fontsize=8.4, fontweight="bold", color=NAVY, linespacing=1.15)
    ax.text(50, 49.5, "Sampling frame\n(the list you draw from)", ha="center", va="center", fontsize=8.4, fontweight="bold", color=NAVY, linespacing=1.15)
    ax.text(50, 38, "Sample\n(cases studied)", ha="center", va="center", fontsize=8.2, fontweight="bold", color=NAVY, linespacing=1.15)
    ax.text(50, 1.5, "Each step narrows the group. A census would study the whole population.", ha="center", fontsize=8.2, color=GREY, style="italic")
    save(fig, "fig_12_1_population.png")


def fig_sampling_tree():
    fig, ax = canvas(10.6, 4.2, (0, 100), (0, 50))
    box(ax, 40, 42, 20, 6, "Sampling techniques", fc=L1, bold=True, color=NAVY, fs=9)
    box(ax, 12, 30, 24, 6, "Probability", fc=L2, bold=True, color=NAVY, fs=9)
    box(ax, 64, 30, 24, 6, "Non-probability", fc=L3, bold=True, color=NAVY, fs=9)
    arrow(ax, 45, 41.3, 26, 36.7, ms=10, lw=1.2); arrow(ax, 55, 41.3, 74, 36.7, ms=10, lw=1.2)
    for i, t in enumerate(["Simple\nrandom", "Systematic", "Stratified", "Cluster", "Multi-\nstage"]):
        x = 0.5 + i * 9.7
        box(ax, x, 12, 9.0, 9, t, fc=WHITE, fs=7.4, ec=NAVY)
        arrow(ax, 24, 29.3, x + 4.5, 21.8, ms=7, lw=0.8, color=GREY)
    for i, t in enumerate(["Quota", "Purposive", "Snowball", "Self-\nselection", "Convenience"]):
        x = 51.5 + i * 9.7
        box(ax, x, 12, 9.0, 9, t, fc=WHITE, fs=7.4, ec=NAVY)
        arrow(ax, 76, 29.3, x + 4.5, 21.8, ms=7, lw=0.8, color=GREY)
    ax.text(24, 6, "known chance of selection;\nstatistical inference possible", ha="center", fontsize=8, color=GREY, style="italic")
    ax.text(76, 6, "chance of selection unknown;\ngeneralise on logical grounds", ha="center", fontsize=8, color=GREY, style="italic")
    save(fig, "fig_12_2_sampling_tree.png")


def fig_publication():
    fig, ax = canvas(9.4, 3.8, (0, 100), (0, 46))
    top = [("Choose\njournal", 1), ("Submit\nmanuscript", 20), ("Editor\nscreening", 39), ("Peer\nreview", 58), ("Decision", 77)]
    for t, x in top:
        box(ax, x, 32, 15, 10, t, fc=L1 if t.startswith(("Choose", "Submit")) else (L2 if "review" in t or "screening" in t else L3), fs=8.4, bold=True, color=NAVY)
    for _, x in top[:-1]:
        arrow(ax, x + 15.4, 37, x + 18.6, 37, ms=9, lw=1.2)
    box(ax, 33, 6, 24, 10, "Reject: improve the paper,\nthen resubmit elsewhere", fc=WHITE, ec=GREY, fs=7.8)
    box(ax, 62, 6, 22, 10, "Revise and reply to\nevery comment", fc=L4, ec=RED, fs=7.8)
    box(ax, 88, 6, 11, 10, "Accept", fc=L2, fs=8.4, bold=True, color=NAVY)
    arrow(ax, 46.5, 31.2, 46.5, 17, color=GREY, ls="--", ms=9, lw=1.1)
    ax.text(48, 24, "desk\nrejection", fontsize=7.4, color=GREY, style="italic", va="center")
    arrow(ax, 82, 31.2, 94, 17, ms=9, lw=1.2); arrow(ax, 84, 31.2, 76, 17, color=RED, ms=9, lw=1.2); arrow(ax, 80, 31.2, 54, 17, color=GREY, ms=9, lw=1.0, ls="--")
    arrow(ax, 66, 17.0, 63.5, 31.2, color=RED, ms=9, lw=1.2)
    ax.text(70.5, 24, "revision\nloop", fontsize=7.4, color=RED, style="italic", va="center", ha="center")
    arrow(ax, 33, 11, 8.5, 31.2, color=GREY, ms=9, lw=1.0, ls="--", rad=-0.15)
    save(fig, "fig_15_2_publication.png")



def fig_onion():
    fig, ax = plt.subplots(figsize=(9.4, 5.6))
    ax.set_xlim(-11, 27); ax.set_ylim(-12.5, 11); ax.set_aspect("equal"); ax.axis("off")
    layers = [(10.0, "#fbe9e2"), (8.3, "#fde4d0"), (6.6, "#e6f2d0"), (4.9, "#d9ecc0"), (3.4, "#cfe7e0"), (1.9, "#eef2f7")]
    for r, c in layers:
        ax.add_patch(Circle((0, 0), r, fc=c, ec="#a33", lw=1.1))
    for k, (r, c) in enumerate(layers):
        yy = r - 0.85 if k < 5 else 0
        ax.text(0, yy, str(k + 1), ha="center", va="center", fontsize=9, fontweight="bold", color=NAVY)
    rows = [("1  Research philosophy", "Positivism, critical realism, interpretivism,\npostmodernism, pragmatism", 2),
            ("2  Approach to theory development", "Deduction, induction, abduction", 1),
            ("3  Methodological choice", "Mono method (quantitative or qualitative),\nmulti-method, mixed methods", 2),
            ("4  Strategy", "Experiment, survey, archival research, case study,\nethnography, action research, grounded theory,\nnarrative inquiry", 3),
            ("5  Time horizon", "Cross-sectional, longitudinal", 1),
            ("6  Techniques and procedures", "Data collection and data analysis", 1)]
    y = 10.3
    for nm, t, nl in rows:
        ax.text(11.5, y, nm, fontsize=8.8, fontweight="bold", color=NAVY, va="top")
        ax.text(11.5, y - 1.1, t, fontsize=7.8, color="#222", va="top", linespacing=1.25)
        y -= 2.0 + 0.95 * nl
    ax.text(11.5, -11.4, "Work from the outside in: each layer must fit the one outside it.", fontsize=7.8, color=GOLD, style="italic", va="center")
    save(fig, "fig_8_1_onion.png")


def fig_gantt():
    fig, ax = plt.subplots(figsize=(7.6, 3.3))
    tasks = [("Literature review", 0, 6), ("Refine questions and design", 3, 3), ("Draft questionnaire", 5, 2), ("Pilot test and revise", 7, 2),
             ("Main data collection", 9, 4), ("Data analysis", 12, 3), ("Write up findings", 14, 4), ("Revise and submit", 17, 2)]
    for i, (t, s0, d0) in enumerate(tasks):
        ax.barh(len(tasks) - 1 - i, d0, left=s0, color=TEAL if i % 2 == 0 else NAVY, height=0.55)
    ax.set_yticks(range(len(tasks))); ax.set_yticklabels([t for t, _, _ in tasks][::-1], fontsize=8.6)
    ax.set_xticks(range(0, 20, 2)); ax.set_xticklabels([f"M{m+1}" for m in range(0, 20, 2)], fontsize=8)
    ax.set_xlim(0, 19.5); ax.grid(axis="x", color="#ddd"); ax.set_axisbelow(True)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    ax.set_title("Example project timescale (months). Pilot revisions come before main data collection.", fontsize=7.6, color=NAVY, loc="left")
    save(fig, "fig_14_1_gantt.png")


if __name__ == "__main__":
    for fn in [fig_process, fig_funnel_problem, fig_funnel_intro, fig_variables, fig_variable_examples, fig_scales, fig_targets, fig_review_types,
               fig_prisma, fig_onion, fig_spectrum, fig_approaches, fig_mixed, fig_population, fig_sampling_tree, fig_sampling_dots,
               fig_questionnaire_steps, fig_scale_examples, fig_gantt, fig_publication]:
        fn(); print("ok", fn.__name__)
