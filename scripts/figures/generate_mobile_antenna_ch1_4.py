# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = [
#   "matplotlib==3.10.1",
#   "numpy==2.2.5",
#   "pillow==11.2.1",
# ]
# ///
"""# noqa: SIZE_OK - cohesive generator for the reviewed Chapter 1-4 figure set."""

from __future__ import annotations

import csv
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, ConnectionPatch, FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "figures"
SCRIPT_DIR = Path(__file__).resolve().parent
SRC = SCRIPT_DIR / "source" / "thesis_figures"
DATA = SCRIPT_DIR / "data"
FONT_DIR = Path(matplotlib.get_data_path()) / "fonts" / "ttf"
FONT_REGULAR = FONT_DIR / "DejaVuSans.ttf"
FONT_BOLD = FONT_DIR / "DejaVuSans-Bold.ttf"
OUT.mkdir(parents=True, exist_ok=True)

# Site-aligned, restrained palette.
PAPER = "#FFFEFB"
INK = "#17191C"
MUTED = "#5F6368"
RULE = "#D8D4CB"
BLUE = "#145DA0"
LIGHT_GREY = "#F0EEE8"
PAPER_RGB = (255, 254, 251)
INK_RGB = (23, 25, 28)
MUTED_RGB = (95, 99, 104)
RULE_RGB = (216, 212, 203)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.labelsize": 10,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 9,
    "axes.edgecolor": INK,
    "axes.labelcolor": INK,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "text.color": INK,
    "figure.facecolor": PAPER,
    "axes.facecolor": PAPER,
    "savefig.facecolor": PAPER,
    # Text is exported as glyph outlines. With "none" the SVG asks the browser for
    # DejaVu Sans, which most readers do not have, so labels fall back to another
    # font and mathtext symbols such as |J_s| collide.
    "svg.fonttype": "path",
    "svg.hashsalt": "mobile-antenna-ch1-4",
})

# Conceptual chassis used in Chapters 1-3: 150 mm x 80 mm, drawn to scale.
L_BOARD = 10.0
W_BOARD = 10.0 * 80.0 / 150.0


def save(fig: plt.Figure, stem: str, dpi: int = 300, svg: bool = True) -> None:
    fig.savefig(OUT / f"{stem}.png", dpi=dpi, bbox_inches="tight", pad_inches=0.06)
    if svg:
        svg_path = OUT / f"{stem}.svg"
        fig.savefig(svg_path, bbox_inches="tight", pad_inches=0.06, metadata={"Date": None})
        svg_text = svg_path.read_text(encoding="utf-8")
        svg_path.write_text(
            "\n".join(line.rstrip() for line in svg_text.splitlines()) + "\n",
            encoding="utf-8",
        )
    plt.close(fig)


def save_webp_variants(stem: str, widths: tuple[int, ...] = (720, 1200)) -> None:
    """Responsive WebP variants derived from the generated PNG."""
    with Image.open(OUT / f"{stem}.png") as im:
        rgb = im.convert("RGB")
        for width in widths:
            height = round(rgb.height * width / rgb.width)
            rgb.resize((width, height), Image.Resampling.LANCZOS).save(
                OUT / f"{stem}-{width}w.webp", lossless=True, method=6)


def clean_axes(ax, grid: bool = False) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_linewidth(0.8)
    ax.spines["bottom"].set_linewidth(0.8)
    ax.tick_params(width=0.8, length=3)
    if grid:
        ax.grid(axis="y", color=RULE, linewidth=0.6, alpha=0.85)
        ax.set_axisbelow(True)


def dim(ax, p1, p2, label, side="above", gap=0.0, fontsize=8.5):
    """Dimension line with the label beside the line, never on top of it."""
    ax.annotate("", xy=p2, xytext=p1, annotation_clip=False,
                arrowprops={"arrowstyle": "<->", "color": MUTED, "linewidth": 0.8,
                            "shrinkA": 0, "shrinkB": 0})
    mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
    kw = {"fontsize": fontsize, "color": MUTED, "clip_on": False}
    if side == "above":
        ax.text(mx, my + gap, label, ha="center", va="bottom", **kw)
    elif side == "below":
        ax.text(mx, my - gap, label, ha="center", va="top", **kw)
    elif side == "right":
        ax.text(mx + gap, my, label, ha="left", va="center", **kw)
    else:
        ax.text(mx - gap, my, label, ha="right", va="center", **kw)


def leader(ax, text, xy, xytext, ha="left", va="center", fontsize=8.2, color=INK, weight="normal"):
    ax.annotate(text, xy=xy, xytext=xytext, ha=ha, va=va, fontsize=fontsize, color=color,
                fontweight=weight, annotation_clip=False,
                arrowprops={"arrowstyle": "-", "color": MUTED, "linewidth": 0.7,
                            "shrinkA": 2, "shrinkB": 0})


def draw_board(ax, regions=("left", "right"), rows=(0.25, 0.5, 0.75), ncol=9):
    """Same first-order long-axis chassis-mode reference in every figure (top view).

    Arrow length and line weight follow sin(pi*x/L). The dashed end bands mark
    charge / fringing-E magnitude only; signed charge is intentionally omitted
    because current and charge phasors are not in phase.
    """
    L, W = L_BOARD, W_BOARD
    ax.add_patch(Rectangle((0, 0), L, W, facecolor=LIGHT_GREY, edgecolor=INK, linewidth=1.0, zorder=1))
    xs = np.linspace(0.85, L - 0.85, ncol)
    for fy in rows:
        for x in xs:
            amp = math.sin(math.pi * x / L)
            ln = 0.30 + 0.62 * amp
            ax.add_patch(FancyArrowPatch((x - ln / 2, fy * W), (x + ln / 2, fy * W),
                                         arrowstyle="-|>", mutation_scale=6.5,
                                         linewidth=0.55 + 1.15 * amp, color=BLUE,
                                         shrinkA=0, shrinkB=0, zorder=3))
    for side in regions:
        x0 = -0.2 if side == "left" else L - 0.2
        ax.add_patch(Rectangle((x0, 0.25), 0.4, W - 0.5, fill=False, edgecolor=MUTED,
                               linewidth=0.8, linestyle=(0, (3, 2)), zorder=4, clip_on=False))


def fig1_1_textbook_and_handset():
    """Schematic only: no simulation data. Shipped as PNG plus WebP variants."""
    fig = plt.figure(figsize=(9.4, 4.3))
    # (a) Textbook model, side view.
    ax = fig.add_axes([0.015, 0.06, 0.33, 0.80])
    ax.set_xlim(0, 10)
    ax.set_ylim(-1.9, 7.6)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.add_patch(Rectangle((0.7, -0.2), 8.6, 0.2, facecolor=LIGHT_GREY, edgecolor=INK, linewidth=1.0))
    for xa, xb in ((0.05, 0.7), (9.3, 9.95)):
        ax.plot([xa, xb], [-0.1, -0.1], color=MUTED, linewidth=1.0, linestyle=(0, (2, 2)))
    ax.plot([5, 5], [0.16, 3.4], color=INK, linewidth=3.0, solid_capstyle="butt")
    ax.plot(5, 0.08, marker="o", markersize=5.5, markerfacecolor=PAPER, markeredgecolor=INK, markeredgewidth=1.0)
    ax.add_patch(FancyArrowPatch((4.62, 0.9), (4.62, 2.5), arrowstyle="-|>", mutation_scale=8,
                                 linewidth=1.5, color=BLUE, shrinkA=0, shrinkB=0))
    for r in (3.0, 3.8, 4.6):
        for a0, a1 in ((18, 68), (112, 162)):
            t = np.radians(np.linspace(a0, a1, 60))
            ax.plot(5 + r * np.cos(t), 1.7 + r * np.sin(t), color=MUTED, linewidth=0.9)
    ax.text(5.35, 3.0, "monopole", fontsize=8.4, va="center")
    ax.text(5.35, 0.48, "feed", fontsize=8.4, va="center")
    ax.text(4.42, 1.7, "current", fontsize=8.2, color=BLUE, ha="right", va="center")
    ax.text(5.0, 6.9, "radiated field", fontsize=8.2, color=MUTED, ha="center", va="center")
    ax.text(5.0, -0.75, "ground plane (assumed infinite)", fontsize=8.4, color=MUTED, ha="center", va="center")
    fig.text(0.02, 0.93, "(a)", fontweight="bold", fontsize=10, va="center")
    fig.text(0.055, 0.93, "Textbook model: isolated radiator", fontsize=9.3, va="center")

    # (b) Handset, top view.
    ax = fig.add_axes([0.385, 0.06, 0.60, 0.80])
    ax.set_xlim(-16, 176)
    ax.set_ylim(-25, 99)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.add_patch(FancyBboxPatch((-3, -3), 156, 78, boxstyle="round,pad=0,rounding_size=9",
                                facecolor=PAPER, edgecolor=INK, linewidth=2.2, zorder=1))
    ax.add_patch(Rectangle((10, 0), 140, 72, facecolor=LIGHT_GREY, edgecolor=INK, linewidth=0.9, zorder=2))
    # Antenna element in the clearance at the left (short) end.
    ax.plot([10, 4.5, 4.5], [52, 52, 14], color=INK, linewidth=2.8, solid_joinstyle="miter",
            solid_capstyle="butt", zorder=4)
    ax.plot(10, 52, marker="o", markersize=5.5, markerfacecolor=PAPER, markeredgecolor=INK,
            markeredgewidth=1.0, zorder=5)
    for (x, y, bw, bh, name) in ((26, 41, 32, 22, "shield can"), (26, 9, 24, 19, "shield can"),
                                 (66, 10, 68, 52, "battery")):
        ax.add_patch(Rectangle((x, y), bw, bh, facecolor=PAPER, edgecolor=INK, linewidth=0.9, zorder=3))
        ax.text(x + bw / 2, y + bh / 2, name, fontsize=8.0, color=MUTED, ha="center", va="center", zorder=4)
    for x, y in ((45, -3), (112, -3), (45, 72), (112, 72)):
        ax.add_patch(Rectangle((x - 1.6, y), 3.2, 3, facecolor=INK, edgecolor=INK, zorder=4))
    xs = np.linspace(24, 138, 8)
    for y in (4.2, 67.8):
        for x in xs:
            amp = math.sin(math.pi * (x - 10) / 140)
            ln = 5.0 + 8.5 * amp
            ax.add_patch(FancyArrowPatch((x - ln / 2, y), (x + ln / 2, y), arrowstyle="-|>", mutation_scale=6.5,
                                         linewidth=0.6 + 1.1 * amp, color=BLUE, shrinkA=0, shrinkB=0, zorder=5))
    ax.text(12.5, 52, "feed", fontsize=7.8, va="center", zorder=5)
    ax.text(55, 34.5, "PCB\nground", fontsize=8.0, color=MUTED, ha="center", va="center", zorder=4)
    leader(ax, "antenna element", (4.5, 15), (-14, -14), ha="left")
    leader(ax, "metal frame", (78, 75), (78, 89), ha="center")
    leader(ax, "frame–ground contact", (112, 75), (132, 89), ha="center")
    ax.text(96, -14, "blue arrows: surface current (schematic, not simulated)",
            fontsize=8.2, color=BLUE, ha="center", va="center")
    fig.text(0.385, 0.93, "(b)", fontweight="bold", fontsize=10, va="center")
    fig.text(0.42, 0.93, "Handset: the element drives current on the whole conducting structure",
             fontsize=9.3, va="center")
    save(fig, "fig1_1", svg=False)
    save_webp_variants("fig1_1")


def fig1_2_small_antenna_q():
    ka = np.linspace(0.10, 1.20, 500)
    q = 1 / ka**3 + 1 / ka
    fig, ax = plt.subplots(figsize=(7.5, 4.5), constrained_layout=True)
    ax.axvspan(0.10, 0.50, color=LIGHT_GREY, zorder=0)
    ax.semilogy(ka, q, color=BLUE, linewidth=2.0,
                label=r"Lower bound on $Q$ (single-mode Chu limit):  $(ka)^{-3} + (ka)^{-1}$")
    ax.axvline(0.5, color=MUTED, linewidth=0.8, linestyle=(0, (3, 3)))
    ax.text(0.30, 1.25, "electrically small\n" + r"($ka < 0.5$)", ha="center", va="bottom", color=MUTED, fontsize=8.8)

    # Worked points for the Chapter 4 geometry at 800 MHz: a is half the diagonal
    # of the 25 mm x 5 mm clearance, and of the 115 mm x 50 mm ground plane.
    k = 2 * math.pi * 800e6 / 299792458.0
    ka_el = k * math.hypot(25, 5) / 2e3
    ka_bd = k * math.hypot(115, 50) / 2e3
    q_el = 1 / ka_el**3 + 1 / ka_el
    q_bd = 1 / ka_bd**3 + 1 / ka_bd
    mk = {"marker": "o", "markersize": 7, "markerfacecolor": PAPER, "markeredgecolor": INK,
          "markeredgewidth": 1.4, "linestyle": "none", "zorder": 6}
    ax.plot(ka_el, q_el, **mk)
    ax.plot(ka_bd, q_bd, **mk)
    arrow = {"arrowstyle": "-", "color": MUTED, "linewidth": 0.7, "shrinkA": 2, "shrinkB": 5}
    ax.annotate("antenna clearance alone\n(25 mm × 5 mm at 800 MHz)\n"
                + rf"$ka \approx {ka_el:.2f}$,  $Q \geq {q_el:.0f}$",
                xy=(ka_el, q_el), xytext=(0.535, 230), ha="left", va="center", fontsize=8.4, arrowprops=arrow)
    ax.annotate("same clearance + ground plane\n(115 mm × 50 mm at 800 MHz)\n"
                + rf"$ka \approx {ka_bd:.2f}$,  $Q \geq {q_bd:.1f}$",
                xy=(ka_bd, q_bd), xytext=(0.80, 13), ha="center", va="center", fontsize=8.4, arrowprops=arrow)
    ax.set_xlim(0.1, 1.2)
    ax.set_ylim(1, 2000)
    ax.set_xlabel(r"Electrical size, $ka$  ($a$ = radius of the smallest enclosing sphere)")
    ax.set_ylabel(r"Minimum radiation $Q$")
    clean_axes(ax, grid=True)
    ax.legend(frameon=False, loc="upper right")

    # Right axis: matched -6 dB (VSWR 3:1) fractional bandwidth, 2 / (sqrt(3) Q).
    ax2 = ax.twinx()
    ax2.set_yscale("log")
    ax2.set_ylim(ax.get_ylim())
    ax2.set_yticks([1154.7, 115.47, 11.547])
    ax2.set_yticklabels(["0.1%", "1%", "10%"])
    ax2.minorticks_off()
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_linewidth(0.8)
    ax2.tick_params(width=0.8, length=3)
    ax2.set_ylabel(r"Max. −6 dB fractional bandwidth $\approx 1.155/Q$  ($Q \gg 1$)")
    save(fig, "fig1_2")


def fig1_3_source_location():
    L, W = L_BOARD, W_BOARD
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.72))
    fig.subplots_adjust(left=0.02, right=0.99, top=0.985, bottom=0.085, wspace=0.04)
    titles = ("Source near a short end", "Source at the middle of a long edge")
    results = ("Strong modal E-field at the source  →  strong coupling to this mode",
               "Weak modal E-field at the source  →  weak coupling to this mode")
    for i, ax in enumerate(axes):
        draw_board(ax)
        # Identical compact source, only moved.
        if i == 0:
            yb = 0.74 * W
            ax.plot([-0.10, -0.84], [yb, yb], color=INK, linewidth=2.0, solid_capstyle="butt")
            ax.plot([-0.84, -0.84], [yb + 0.035, yb - 0.62], color=INK, linewidth=2.0, solid_capstyle="butt")
            ax.plot([-0.10, -0.10], [yb - 0.12, yb + 0.12], color=INK, linewidth=1.0)
            ax.text(-0.84, yb + 0.22, "same\nsource", ha="center", va="bottom", fontsize=8.2, color=MUTED)
        else:
            sy = W + 0.10
            ax.plot([5.0, 5.0], [sy, sy + 0.74], color=INK, linewidth=2.0, solid_capstyle="butt")
            ax.plot([4.965, 5.62], [sy + 0.74, sy + 0.74], color=INK, linewidth=2.0, solid_capstyle="butt")
            ax.plot([4.88, 5.12], [sy, sy], color=INK, linewidth=1.0)
            ax.text(5.85, sy + 0.62, "same source", ha="left", va="center", fontsize=8.2, color=MUTED)
        ax.text(0.42, 0.26, "E-field\nmaximum", ha="left", va="bottom", fontsize=8.0, color=MUTED)
        ax.text(L - 0.42, 0.26, "E-field\nmaximum", ha="right", va="bottom", fontsize=8.0, color=MUTED)
        ax.text(L / 2, 0.375 * W, "current maximum, E-field minimum", ha="center", va="center",
                fontsize=8.0, color=BLUE)
        ax.text(L / 2, -0.72, results[i], ha="center", va="center", fontsize=8.6, color=INK)
        ax.text(-1.45, W + 1.55, f"({'ab'[i]})", fontweight="bold", fontsize=10, va="center")
        ax.text(L / 2, W + 1.55, titles[i], ha="center", va="center", fontsize=9.3)
        ax.set_xlim(-1.5, 10.6)
        ax.set_ylim(-1.15, W + 1.85)
        ax.set_aspect("equal")
        ax.axis("off")
    fig.text(0.5, 0.04,
             "Same first-order chassis mode in both panels; only the source location changes. "
             "Schematic for an open-ended source, not simulation data.",
             ha="center", va="center", fontsize=8.5, color=MUTED)
    save(fig, "fig1_3")


def fig2_1_mode_profile():
    L, W = L_BOARD, W_BOARD
    fw, fh = 7.6, 7.25
    left, width = 0.125, 0.76
    plate_h = fw * width * (W / L) / fh
    top = 1 - 0.80 / fh
    fig = plt.figure(figsize=(fw, fh))
    # (a) Plate drawn to scale and sharing the x extent of the curves in (b).
    ax0 = fig.add_axes([left, top - plate_h, width, plate_h])
    draw_board(ax0)
    ax0.set_xlim(0, L)
    ax0.set_ylim(0, W)
    ax0.axis("off")
    for art in ax0.patches:
        art.set_clip_on(False)
    ax0.text(L / 2, 0.375 * W, "surface-current maximum", color=BLUE, ha="center", va="center", fontsize=8.8)
    ax0.text(0.42, 0.26, "charge / fringing-E\nmaximum", color=MUTED, ha="left", va="bottom", fontsize=8.2)
    ax0.text(L - 0.42, 0.26, "charge / fringing-E\nmaximum", color=MUTED, ha="right", va="bottom", fontsize=8.2)
    dim(ax0, (0, W + 0.32), (L, W + 0.32), "150 mm", side="above", gap=0.06)
    dim(ax0, (L + 0.55, 0), (L + 0.55, W), "80 mm", side="right", gap=0.12)
    fig.text(0.02, 0.972, "(a)", fontweight="bold", fontsize=10, va="center")
    fig.text(left + width / 2, 0.972, "Simplified long-axis chassis mode (top view, to scale)",
             ha="center", va="center", fontsize=9.3)

    ax1 = fig.add_axes([left, 0.085, width, 0.275])
    x = np.linspace(0, 1, 500)
    ax1.plot(x, np.sin(np.pi * x), color=BLUE, linewidth=2.0, label=r"Surface-current envelope $|J_s|$")
    ax1.plot(x, np.abs(np.cos(np.pi * x)), color=MUTED, linewidth=1.7, linestyle=(0, (5, 3)),
             label=r"Surface-charge / fringing-$E$ proxy")
    ax1.set_xlim(0, 1)
    ax1.set_ylim(0, 1.05)
    ax1.set_xlabel(r"Normalized position along the long axis, $x/L$  (aligned with the plate above)")
    ax1.set_ylabel("Normalized amplitude")
    clean_axes(ax1, grid=True)
    ax1.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.03), ncol=2, handlelength=2.6)
    fig.text(0.02, 0.405, "(b)", fontweight="bold", fontsize=10, va="center")
    save(fig, "fig2_1")


def fig3_1_coupling_elements():
    """Reaction view of chassis-mode excitation (dissertation Eqs. (9) and (10)).

    Three encodings are kept apart: blue is the modal current J_n, muted grey is a
    modal field (E_n or H_n), and heavy ink is an impressed source current (J^i or M^i).
    """
    L, W = L_BOARD, W_BOARD
    fw = 9.2
    xlim, ylim = (-2.35, 10.75), (-0.75, W + 1.55)
    ax_w_in = 4.42
    ax_h_in = ax_w_in * (ylim[1] - ylim[0]) / (xlim[1] - xlim[0])
    title_in, inset_in, gap_in, foot_in = 0.86, 1.72, 0.12, 0.62
    fh = title_in + ax_h_in + gap_in + inset_in + foot_in
    fig = plt.figure(figsize=(fw, fh))
    lefts = (0.012, 0.508)
    top_b = (foot_in + inset_in + gap_in) / fh
    axes = [fig.add_axes([lf, top_b, ax_w_in / fw, ax_h_in / fh]) for lf in lefts]
    insets = [fig.add_axes([lf, foot_in / fh, ax_w_in / fw, inset_in / fh]) for lf in lefts]

    def source_arrow(ax, p0, p1, scale=11.0):
        ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=scale, linewidth=2.3,
                                     color=INK, shrinkA=0, shrinkB=0, zorder=7))

    def field_arrow(ax, p0, p1, scale=7.0):
        ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=scale, linewidth=0.9,
                                     color=MUTED, shrinkA=0, shrinkB=0, zorder=4))

    def out_of_page(ax, xy, radius, color, linewidth, dot):
        ax.add_patch(Circle(xy, radius, facecolor=PAPER, edgecolor=color, linewidth=linewidth, zorder=6))
        ax.add_patch(Circle(xy, dot, facecolor=color, edgecolor=color, zorder=7))

    ty, ey = 1 - 0.21 / fh, 1 - 0.58 / fh
    for lf, lab, title, eq in (
            (lefts[0], "(a)", "J-type source at a modal E-field maximum",
             r"$V_n^{\,i}=\int \mathbf{E}_n\cdot\mathbf{J}^{\,i}\,d\tau$"),
            (lefts[1], "(b)", "M-type source at a modal H-field maximum",
             r"$V_n^{\,i}=-\int \mathbf{H}_n\cdot\mathbf{M}^{\,i}\,d\tau$")):
        fig.text(lf + 0.008, ty, lab, fontweight="bold", fontsize=10, va="center")
        fig.text(lf + 0.045, ty, title, fontsize=9.3, va="center")
        fig.text(lf + 0.045, ey, eq, fontsize=10.6, va="center")

    # (a) CCE at the short end, top view. The source current crosses the gap along
    # the modal E field, so E_n . J^i is large.
    ax = axes[0]
    draw_board(ax, regions=("right",))
    gap = 0.80
    ax.add_patch(Rectangle((-gap - 0.36, 0.2 * W), 0.36, 0.6 * W, facecolor=PAPER, edgecolor=INK, linewidth=1.5))
    for fy in (0.27, 0.37, 0.63, 0.73):
        field_arrow(ax, (-0.06, fy * W), (-gap + 0.06, fy * W), scale=5.5)
    source_arrow(ax, (0.0, 0.5 * W), (-gap, 0.5 * W), scale=12)
    ax.text(-gap - 0.18, 0.8 * W + 0.18, "CCE", ha="center", va="bottom", fontsize=8.8, fontweight="bold")
    ax.text(-0.14, 0.2 * W - 0.18, r"modal $\mathbf{E}_n$" "\n" "at the end", ha="right", va="top",
            fontsize=8.2, color=MUTED)
    leader(ax, r"source current $\mathbf{J}^{\,i}$ (feed)" "\n" r"parallel to $\mathbf{E}_n$",
           (-gap / 2, 0.5 * W + 0.07), (0.42, 0.5 * W + 0.66), ha="left", fontsize=8.4)
    ax.text(0.42, 0.26, "charge / E-field maximum\n(current minimum)", ha="left", va="bottom", fontsize=8.0, color=MUTED)
    ax.text(L - 0.42, 0.26, "E-field\nmaximum", ha="right", va="bottom", fontsize=8.0, color=MUTED)
    ax.text(L / 2, 0.375 * W, r"modal current $\mathbf{J}_n$ maximum", ha="center", va="center", fontsize=8.0,
            color=BLUE)

    # (b) ICE at the long-edge center, top view. With J_n along +x, H_n at this edge
    # points out of the board. A loop current that runs counter-clockwise in this
    # view has its equivalent magnetic current M^i in the same direction.
    ax = axes[1]
    draw_board(ax)
    x0, x1, yt = 4.0, 6.0, W + 0.96
    ys = W + 0.50
    ax.plot([x0, x0, x1, x1], [W, yt, yt, W + 0.24], color=INK, linewidth=1.8, solid_joinstyle="miter",
            solid_capstyle="butt")
    ax.plot(x1, W + 0.12, marker="o", markersize=5, markerfacecolor=PAPER, markeredgecolor=INK,
            markeredgewidth=1.0, zorder=6)
    ax.add_patch(FancyArrowPatch((5.16, yt), (4.84, yt), arrowstyle="-|>", mutation_scale=12, linewidth=0,
                                 color=INK, shrinkA=0, shrinkB=0, zorder=7))
    for xc in (4.45, 5.55):
        out_of_page(ax, (xc, ys), 0.13, MUTED, 0.8, 0.033)
    out_of_page(ax, (5.0, ys), 0.20, INK, 1.9, 0.075)
    ax.text(5.0, yt + 0.14, "ICE", ha="center", va="bottom", fontsize=8.8, fontweight="bold")
    leader(ax, "feed", (x1 + 0.08, W + 0.12), (6.65, W + 0.16), ha="left")
    leader(ax, r"equivalent $\mathbf{M}^{\,i}$" "\n" "(out of the board)", (5.09, ys + 0.18), (6.65, W + 1.04),
           ha="left", fontsize=8.4)
    leader(ax, r"modal $\mathbf{H}_n$" "\n" "(out of the board)", (4.33, ys), (3.62, W + 0.36), ha="right",
           color=MUTED)
    leader(ax, r"loop current $I$", (4.80, yt + 0.06), (3.62, W + 1.20), ha="right")
    ax.text(L / 2, 0.375 * W, r"modal current $\mathbf{J}_n$ maximum", ha="center", va="center", fontsize=8.0,
            color=BLUE)
    ax.text(0.42, 0.26, "E-field\nmaximum", ha="left", va="bottom", fontsize=8.0, color=MUTED)
    ax.text(L - 0.42, 0.26, "E-field\nmaximum", ha="right", va="bottom", fontsize=8.0, color=MUTED)
    for ax in axes:
        ax.set_xlim(*xlim)
        ax.set_ylim(*ylim)
        ax.set_aspect("equal")
        ax.axis("off")

    # (a) Section: side view of the short end. E_n is the field of the chassis mode
    # itself, so it fringes out of the ground end and is not drawn as a field that
    # terminates on the coupling element.
    ax = insets[0]
    ax.plot([0, 2.25], [0, 0], color=INK, linewidth=3.2, solid_capstyle="butt")
    ax.plot([2.25, 2.85], [0, 0], color=INK, linewidth=3.2, linestyle=(0, (1.1, 1.1)))
    ax.plot([-gap - 0.36, -gap], [0, 0], color=INK, linewidth=3.2, solid_capstyle="butt")
    s = np.linspace(0, 1, 60)
    for sgn in (1, -1):
        for p0, p1, p2 in (((0.00, 0.045), (-0.62, 0.11), (-1.80, 0.47)),
                           ((0.10, 0.030), (0.03, 0.50), (-0.98, 0.66)),
                           ((0.44, 0.030), (0.44, 0.60), (1.22, 0.66))):
            bx = (1 - s) ** 2 * p0[0] + 2 * (1 - s) * s * p1[0] + s ** 2 * p2[0]
            by = (1 - s) ** 2 * p0[1] + 2 * (1 - s) * s * p1[1] + s ** 2 * p2[1]
            ax.plot(bx, sgn * by, color=MUTED, linewidth=0.9)
            field_arrow(ax, (bx[-4], sgn * by[-4]), (bx[-1], sgn * by[-1]))
    source_arrow(ax, (0.0, 0.0), (-gap, 0.0))
    ax.text(-gap - 0.52, 0.0, "CCE", ha="right", va="center", fontsize=8.2, fontweight="bold")
    ax.text(1.75, -0.17, "ground plane (edge-on)", ha="center", va="top", fontsize=8.2, color=MUTED)
    leader(ax, r"$\mathbf{E}_n$ fringing from" "\n" "the ground end", (0.80, 0.585), (1.50, 0.36), ha="left",
           color=MUTED)
    ax.text(-0.42, -0.29, r"$\mathbf{J}^{\,i}$", ha="center", va="center", fontsize=8.8)
    ax.text(-2.05, 0.90, "Side view of the short end", fontsize=8.6, va="center")
    ax.set_xlim(-2.1, 2.99)
    ax.set_ylim(-0.99, 0.99)
    ax.set_aspect("equal")
    ax.axis("off")

    # (b) Section: end view at the long-edge center, looking against the current,
    # so J_n comes out of the page and H_n circulates counter-clockwise. It passes
    # upward through the loop opening, parallel to M^i.
    ax = insets[1]
    c = W / 2
    ax.plot([-c, c], [0, 0], color=INK, linewidth=3.2, solid_capstyle="butt")
    xl = c + 0.88
    ax.plot([xl - 0.13, xl + 0.13], [0, 0], color=INK, linewidth=3.2, solid_capstyle="butt")
    t = np.linspace(0, 2 * np.pi, 240)
    a_outer = c + 0.60
    for a in (c + 0.14, a_outer):
        b = math.sqrt(a * a - c * c)
        ax.plot(a * np.cos(t), b * np.sin(t), color=MUTED, linewidth=0.9)
        field_arrow(ax, (0.1, b), (-0.1, b))
        field_arrow(ax, (-0.1, -b), (0.1, -b))
    field_arrow(ax, (a_outer, -0.13), (a_outer, 0.13))
    for xc in (-1.5, 0.0, 1.5):
        ax.add_patch(Circle((xc, 0.0), 0.17, facecolor=PAPER, edgecolor=BLUE, linewidth=0.9, zorder=5))
        ax.add_patch(Circle((xc, 0.0), 0.05, facecolor=BLUE, edgecolor=BLUE, zorder=6))
    xm = c + 0.37
    source_arrow(ax, (xm, -0.50), (xm, 0.50))
    ax.text(0, -2.3, r"ground plane (end-on); modal current $\mathbf{J}_n$ flows out of the page", ha="center",
            va="center", fontsize=8.2, color=BLUE)
    leader(ax, "ICE conductor", (xl + 0.1, -0.04), (xl + 0.75, -0.80), ha="left")
    leader(ax, r"$\mathbf{M}^{\,i}$ parallel to $\mathbf{H}_n$", (xm + 0.05, 0.38), (xl + 0.75, 0.72), ha="left",
           fontsize=8.4)
    leader(ax, r"modal $\mathbf{H}_n$", (-2.83, 0.94), (-3.90, 1.08), ha="right", color=MUTED)
    ax.set_xlim(-6.9, 9.5)
    half = (9.5 + 6.9) * inset_in / ax_w_in / 2
    ax.text(-6.8, half - 0.32, "End view at the long-edge center", fontsize=8.6, va="center")
    ax.set_ylim(-half, half)
    ax.set_aspect("equal")
    ax.axis("off")

    fig.text(0.5, 0.40 / fh,
             r"$\mathbf{E}_n$, $\mathbf{H}_n$: fields of the chassis mode.   "
             r"$\mathbf{J}^{\,i}$, $\mathbf{M}^{\,i}$: impressed electric and magnetic source currents.",
             ha="center", va="center", fontsize=8.6, color=INK)
    fig.text(0.5, 0.17 / fh,
             "Schematic, not a simulation result. A CCE is a J-type source and an ICE is an M-type source; "
             "a practical antenna mixes both.",
             ha="center", va="center", fontsize=8.4, color=MUTED)
    save(fig, "fig3_1")


def fig4_1_loaded_geometry():
    fw, fh = 8.8, 3.9
    fig = plt.figure(figsize=(fw, fh))
    # (a) Overall ground and clearance, to scale.
    ax_a = fig.add_axes([0.02, 0.06, 0.23, 0.82])
    Wb, Hb, cl = 50.0, 115.0, 5.0
    ax_a.add_patch(Rectangle((0, 0), Wb, Hb, facecolor=LIGHT_GREY, edgecolor=INK, linewidth=1.1))
    ax_a.add_patch(Rectangle((0, Hb - cl), 25.0, cl, facecolor=PAPER, edgecolor=BLUE, linewidth=1.2,
                             linestyle=(0, (4, 2))))
    ax_a.text(Wb / 2, Hb / 2, "ground plane", ha="center", va="center", fontsize=9.0, color=MUTED)
    ax_a.text(Wb / 2, Hb + 4, "top edge = short end", ha="center", va="bottom", fontsize=8.0, color=MUTED)
    dim(ax_a, (0, -6), (Wb, -6), "50 mm", side="below", gap=1.5)
    dim(ax_a, (Wb + 6, 0), (Wb + 6, Hb), "115 mm", side="right", gap=2.0)
    ax_a.set_xlim(-6, 82)
    ax_a.set_ylim(-16, 128)
    ax_a.set_aspect("equal")
    ax_a.axis("off")
    fig.text(0.02, 0.945, "(a)", fontweight="bold", fontsize=10, va="center")
    fig.text(0.055, 0.945, "Ground plane and clearance", fontsize=9.3, va="center")

    # (b) Enlarged clearance as a schematic: the vertical scale is exaggerated.
    # Topology follows the antenna outline visible in the thesis current plots
    # (Fig. 2.13): shorted leg, feed strip at D_f, L after the feed junction,
    # and C between the strip end and the ground on the right.
    box = [0.375, 0.25, 0.60, 0.50]
    ax = fig.add_axes(box)
    xlim, ylim = (-6.5, 34.5), (-3.3, 7.3)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.axis("off")
    ky = ((ylim[1] - ylim[0]) / (box[3] * fh)) / ((xlim[1] - xlim[0]) / (box[2] * fw))  # y units per x unit, on paper
    ax.add_patch(Polygon([(0, -1.9), (31, -1.9), (31, 5), (25, 5), (25, 0), (0, 0)], closed=True,
                         facecolor=LIGHT_GREY, edgecolor="none", zorder=1))
    for xs_, ys_ in (([0, 0], [-1.9, 0]), ([25, 31], [5, 5]), ([0, 25, 25], [0, 0, 5])):
        ax.plot(xs_, ys_, color=INK, linewidth=1.0, zorder=2)
    for xs_, ys_ in (([0, 31], [-1.9, -1.9]), ([31, 31], [-1.9, 5])):
        ax.plot(xs_, ys_, color=MUTED, linewidth=0.8, linestyle=(0, (2, 2)), zorder=2)
    yc, xf = 4.72, 4.3
    kw = {"color": INK, "linewidth": 2.6, "solid_capstyle": "butt", "zorder": 4}
    ax.plot([0.2, 0.2], [0, yc], **kw)                      # shorted leg
    xL0, xL1, xC0, xC1 = 5.9, 9.1, 23.5, 24.3
    for xa, xb in ((0.2 - 0.11, xL0), (xL1, xC0), (xC1, 25.0)):
        ax.plot([xa, xb], [yc, yc], **kw)                   # top strip
    ax.plot([xf, xf], [0.95, yc], **kw)                     # feed strip
    ax.plot(xf, 0.47, marker="o", markersize=7, markerfacecolor=PAPER, markeredgecolor=INK,
            markeredgewidth=1.1, zorder=5)
    # Inductor: four humps.
    n = 4
    r = (xL1 - xL0) / (2 * n)
    t = np.linspace(np.pi, 0, 40)
    for i in range(n):
        cx = xL0 + r * (2 * i + 1)
        ax.plot(cx + r * np.cos(t), yc + r * ky * np.sin(t), color=INK, linewidth=1.6, zorder=4)
    # Capacitor: two plates.
    hp = 1.25 * ky
    for xp in (xC0, xC1):
        ax.plot([xp, xp], [yc - hp, yc + hp], color=INK, linewidth=2.2, solid_capstyle="butt", zorder=4)
    ax.text((xL0 + xL1) / 2, 6.25, r"series $L$", ha="center", va="bottom", fontsize=8.8)
    ax.text((xC0 + xC1) / 2, 6.25, r"end $C$", ha="center", va="bottom", fontsize=8.8)
    ax.text(xL1 + 0.3, yc - 0.55, "start point", ha="left", va="top", fontsize=8.0, color=MUTED)
    ax.text(xC0 - 0.3, yc - 0.55, "end point", ha="right", va="top", fontsize=8.0, color=MUTED)
    ax.text(xf + 0.9, 0.47, "feed port", ha="left", va="center", fontsize=8.4)
    leader(ax, "shorted\nto ground", (0.2, 3.45), (-1.1, 3.45), ha="right", fontsize=8.4)
    ax.annotate("", xy=(xf, 2.75), xytext=(0.2, 2.75),
                arrowprops={"arrowstyle": "<->", "color": MUTED, "linewidth": 0.8, "shrinkA": 1.5, "shrinkB": 1.5})
    ax.text((0.2 + xf) / 2, 2.4, r"$D_f$", ha="center", va="top", fontsize=8.8, color=MUTED)
    ax.text(14.5, 2.2, "clearance (no metal)", ha="center", va="center", fontsize=8.2, color=MUTED)
    ax.text(15.5, -0.95, "ground plane", ha="center", va="center", fontsize=8.4, color=MUTED)
    ax.text(28.0, 2.5, "ground", ha="center", va="center", fontsize=8.4, color=MUTED)
    dim(ax, (0, -2.75), (25, -2.75), "25 mm", side="below", gap=0.12)
    dim(ax, (32.3, 0), (32.3, 5), "5 mm", side="right", gap=0.4)
    fig.text(0.375, 0.945, "(b)", fontweight="bold", fontsize=10, va="center")
    fig.text(0.41, 0.945, "Loaded antenna in the clearance (enlarged schematic, not to scale)",
             fontsize=9.3, va="center")
    fig.text(0.675, 0.085,
             r"$L$ and $C$ are varied together and $D_f$ is re-adjusted for matching;" "\n"
             "the resonance is kept near 800 MHz.",
             ha="center", va="center", fontsize=8.5, color=MUTED, linespacing=1.4)
    for (pa, pb) in (((25, Hb), (0, 5)), ((25, Hb - cl), (0, 0))):
        fig.add_artist(ConnectionPatch(xyA=pa, coordsA=ax_a.transData, xyB=pb, coordsB=ax.transData,
                                       color=MUTED, linewidth=0.7, linestyle=(0, (3, 2))))
    save(fig, "fig4_1")


def fig4_3_bandwidth():
    with (DATA / "fig4_bandwidth.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    cases = np.array([int(row["case"]) for row in rows])
    sim = np.array([float(row["sim_minus6dB_bandwidth_MHz"]) for row in rows])
    meas = np.array([float(row["meas_minus6dB_bandwidth_MHz"]) for row in rows])
    ticks = [f"#{row['case']}\nL = {float(row['sim_inductor_nH']):g} nH\nC = {float(row['sim_capacitor_pF']):.2f} pF"
             for row in rows]
    fig, ax = plt.subplots(figsize=(7.6, 4.9), constrained_layout=True)
    ax.plot(cases, sim, marker="o", markersize=5.5, linewidth=1.8, color=BLUE,
            label="Simulation: radiation loss only")
    ax.plot(cases, meas, marker="s", markersize=5.2, linewidth=1.5, color=INK,
            linestyle=(0, (4, 2)), label="Measurement")
    for x, v in zip(cases, sim):
        ax.annotate(f"{v:g}", (x, v), xytext=(0, -11), textcoords="offset points", ha="center", va="top",
                    fontsize=8.0, color=BLUE)
    for x, v in zip(cases, meas):
        ax.annotate(f"{v:g}", (x, v), xytext=(0, 8), textcoords="offset points", ha="center", va="bottom",
                    fontsize=8.0, color=INK)
    ax.set_xticks(cases, ticks)
    ax.set_xlabel("more loop-like   ←   tuned loading case (simulated L and C)   →   more monopole-like")
    ax.set_ylabel("−6 dB impedance bandwidth (MHz)")
    ax.set_xlim(0.7, 5.3)
    ax.set_ylim(0, 47)
    clean_axes(ax, grid=True)
    ax.legend(frameon=False, loc="upper left")
    ax.text(0.022, 0.815,
            "Measured bandwidth also includes component, conductor,\n"
            "and dielectric loss. Measured boards used slightly different\n"
            "part values from the simulated L and C shown on the axis.",
            transform=ax.transAxes, ha="left", va="top", fontsize=8.2, color=MUTED, linespacing=1.35)
    save(fig, "fig4_3")


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    path = FONT_BOLD if bold else FONT_REGULAR
    return ImageFont.truetype(str(path), size=size)


def content_cols(arr: np.ndarray) -> tuple[int, int]:
    """First and last column that contain plotted (non-white) pixels."""
    nonwhite = (arr.sum(axis=2) < 700).mean(axis=0) > 0.03
    idx = np.where(nonwhite)[0]
    return int(idx[0]), int(idx[-1]) + 1


def fig2_2_cma_composite():
    ab = Image.open(SRC / "fig2_2_modes_a_b.jpg").convert("RGB")
    bc = Image.open(SRC / "fig2_2_modes_b_c.jpg").convert("RGB")
    ms = Image.open(SRC / "fig2_3_modal_significance.jpg").convert("RGB")
    # Crop the three source mode images without inventing or redrawing simulation data.
    # The two JPEGs are consecutive strips of one thesis figure, so Mode 2 is the
    # bottom of `ab` joined to the top of `bc`. Row extents are measured from the strips.
    j1 = ab.crop((0, 27, ab.width, 276))
    j2 = Image.new("RGB", (ab.width, (517 - 363) + 103), PAPER_RGB)
    j2.paste(ab.crop((0, 363, ab.width, 517)), (0, 0))
    j2.paste(bc.crop((0, 0, bc.width, 103)), (0, 517 - 363))
    j3 = bc.crop((0, 184, bc.width, 432))
    modes = []
    for im in (j1, j2, j3):
        c0, c1 = content_cols(np.asarray(im).astype(int))
        modes.append(im.crop((max(c0 - 4, 0), 0, min(c1 + 4, im.width), im.height)))
    # Trim the empty margin around the modal-significance plot.
    dark = np.asarray(ms).astype(int).sum(axis=2) < 600
    ys, xs = np.where(dark)
    ms = ms.crop((max(xs.min() - 14, 0), max(ys.min() - 14, 0), min(xs.max() + 14, ms.width), min(ys.max() + 14, ms.height)))

    W, pad = 1320, 50
    row_h = max(m.height for m in modes)
    ms_w = 880
    ms_h = round(ms.height * ms_w / ms.width)
    H = 40 + 62 + 3 * (44 + row_h + 26) + 60 + 26 + 58 + ms_h + 30 + 60
    canvas = Image.new("RGB", (W, H), PAPER_RGB)
    d = ImageDraw.Draw(canvas)
    y = 40
    d.text((pad, y), "Characteristic currents", font=font(30, True), fill=INK_RGB)
    y += 62
    for i, m in enumerate(modes, start=1):
        d.text((pad, y), f"Mode {i}  (J{'₁₂₃'[i - 1]})", font=font(24, True), fill=INK_RGB)
        y += 44
        canvas.paste(m, (pad + (W - 2 * pad - m.width) // 2, y))
        y += row_h + 26
    d.text((pad, y), "Colour: relative characteristic-current magnitude (red = strongest, blue = weakest).",
           font=font(21), fill=MUTED_RGB)
    y += 60
    # Fine rule only; no infographic box styling.
    d.line((pad, y, W - pad, y), fill=RULE_RGB, width=2)
    y += 26
    d.text((pad, y), "Modal significance", font=font(30, True), fill=INK_RGB)
    y += 58
    canvas.paste(ms.resize((ms_w, ms_h), Image.Resampling.LANCZOS), ((W - ms_w) // 2, y))
    y += ms_h + 30
    d.text((pad, y), "30 mm × 150 mm rectangular conducting plate; original simulation data from the author's dissertation.",
           font=font(21), fill=MUTED_RGB)
    canvas.save(OUT / "fig2_2.png", dpi=(300, 300))


def fig4_2_current_composite():
    loop = Image.open(SRC / "fig2_13_case1_loop.jpg").convert("RGB")
    mono = Image.open(SRC / "fig2_13_case5_monopole.jpg").convert("RGB")
    # One shared color scale, and two equally sized data panels in case order.
    # `pos` holds the x pixel of each labelled part, read from the source panels.
    colorbar = mono.crop((0, 0, 1010, 78))
    panels = [
        ("(a) Case #1: more loop-like", "Simulation: L = 0.10 nH, C = 1.07 pF",
         loop.crop((0, 78, loop.width, loop.height)), {"L": 46, "C": 789, "feed": 38, "short": 9}),
        ("(b) Case #5: more monopole-like", "Simulation: L = 48.4 nH, C = 0.10 pF",
         mono.crop((0, 78, mono.width, mono.height)), {"L": 122, "C": 801, "feed": 114, "short": 9}),
    ]
    left, W = 205, 1560
    body_h = panels[0][2].height
    H = 172 + 2 * (150 + body_h + 35) + 70
    canvas = Image.new("RGB", (W, H), PAPER_RGB)
    d = ImageDraw.Draw(canvas)
    canvas.paste(colorbar, (left, 28))
    d.text((left, 112), "Logarithmic colour scale, shared by both panels.", font=font(21), fill=MUTED_RGB)
    f_title, f_lab, f_small = font(28, True), font(22), font(21)
    y = 172
    for title, sub, body, pos in panels:
        d.text((40, y), title, font=f_title, fill=INK_RGB)
        d.text((40 + d.textlength(title, font=f_title) + 24, y + 5), sub, font=font(23), fill=MUTED_RGB)
        by = y + 150 - 10
        canvas.paste(body, (left, by))
        strip_y = by + 15          # centre of the top strip in the pasted body
        # L (start point): label above, to the right of the element.
        lx = left + pos["L"]
        d.line((lx, strip_y - 6, lx + 34, by - 34), fill=INK_RGB, width=2)
        d.text((lx + 40, by - 62), "L  (start point)", font=f_lab, fill=INK_RGB)
        # C (end point): label above, to the left of the element.
        cx = left + pos["C"]
        txt = "C  (end point)"
        d.line((cx, strip_y - 6, cx - 34, by - 34), fill=INK_RGB, width=2)
        d.text((cx - 40 - d.textlength(txt, font=f_lab), by - 62), txt, font=f_lab, fill=INK_RGB)
        # Shorted leg: label in the left margin.
        d.line((left + pos["short"], by + 92, left - 14, by + 92), fill=INK_RGB, width=2)
        d.text((40, by + 66), "shorted leg", font=f_lab, fill=INK_RGB)
        d.text((40, by + 94), "(to ground)", font=f_small, fill=MUTED_RGB)
        # Feed port: label inside the white clearance.
        fx = left + pos["feed"]
        d.line((fx - 4, by + 161, fx + 62, by + 128), fill=INK_RGB, width=2)
        d.text((fx + 70, by + 112), "feed port", font=f_lab, fill=INK_RGB)
        d.text((left + 300, by + 190), "ground plane", font=f_small, fill=INK_RGB)
        y = by + body_h + 35
    d.text((40, H - 62),
           "Computed surface-current magnitude at 800 MHz; original thesis simulation output. Text labels added for this note.",
           font=font(21), fill=MUTED_RGB)
    canvas.save(OUT / "fig4_2.png", dpi=(300, 300))


if __name__ == "__main__":
    fig1_1_textbook_and_handset()
    fig1_2_small_antenna_q()
    fig1_3_source_location()
    fig2_1_mode_profile()
    fig2_2_cma_composite()
    fig3_1_coupling_elements()
    fig4_1_loaded_geometry()
    fig4_2_current_composite()
    fig4_3_bandwidth()
    print(f"Generated figures in {OUT}")
