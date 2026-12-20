# Figure source provenance

Source document:

M.-G. Kim, *Performance Enhancement of Multiband Ground Radiation Antenna Using Multi-Resonant Loops*, Ph.D. dissertation, Hanyang University, 2020.

## Actual simulation panels

| Local source file | Dissertation source | Printed page | PDF page | Use |
|---|---|---:|---:|---|
| `source/thesis_figures/fig2_2_modes_a_b.jpg` | Fig. 2.2 | 17 | 32 | characteristic currents |
| `source/thesis_figures/fig2_2_modes_b_c.jpg` | Fig. 2.2 | 17 | 32 | characteristic currents |
| `source/thesis_figures/fig2_3_modal_significance.jpg` | Fig. 2.3 | 17 | 32 | modal significance |
| `source/thesis_figures/fig2_13_case5_monopole.jpg` | Fig. 2.13(a) | 34 | 49 | more monopole-like current |
| `source/thesis_figures/fig2_13_case1_loop.jpg` | Fig. 2.13(b) | 34 | 49 | more loop-like current |

These files are extracted from embedded images in the author-supplied dissertation PDF. The generator only crops, resizes, labels, and composes them. It does not synthesize current vectors, current magnitudes, or modal-significance curves.

- `fig2_2`: the two `fig2_2_modes_*` files are consecutive strips of the same dissertation figure. Mode 2 straddles the cut, so the generator joins the bottom rows of the `a_b` strip to the top rows of the `b_c` strip. The colour note under the panels describes relative magnitude only; the dissertation figure carries no numeric colour scale and the frequency of each current plot is not recorded here.
- `fig4_2`: panels are shown in case order, so the note's (a) is dissertation Fig. 2.13(b) and the note's (b) is Fig. 2.13(a). The text labels (L, C, feed port, shorted leg, ground plane) are added by the generator at pixel positions read from the source panels. "Start point" and "end point" follow the axis labels of the current sketch in Fig. 2.13.

## Numerical data

`data/fig4_bandwidth.csv` transcribes:

- simulated values from Table 2.5, printed p. 34 / PDF p. 49;
- measured values from Table 2.6, printed p. 36 / PDF p. 51.

All values are -6 dB impedance bandwidths for cases tuned near 800 MHz. The tick labels of `fig4_3` show the simulated inductor and capacitor values; the measured boards used the slightly different part values in the `meas_*` columns.

## Reproduced line drawing

`fig4_1` is a new vector drawing, not an extracted screenshot.

- Panel (a) reproduces the dimensions in dissertation Fig. 2.12, printed p. 33 / PDF p. 48: a 50 mm × 115 mm ground plane with a 5 mm × 25 mm clearance.
- Panel (b) is an enlarged schematic and is not to scale. Its topology follows the dissertation text on printed p. 31 / PDF p. 46 (an inverted-F structure with a series inductor at the start point, a series capacitor at the end point, and feed distance D_f adjusted for matching) and the antenna outline visible in the Fig. 2.13 current plots. The exact position of the inductor along the strip was read from Fig. 2.13 and has not been compared with Fig. 2.12.

## Schematics and computed annotations

`fig1_1`, `fig1_3`, `fig2_1`, and `fig3_1` are schematics drawn by the generator. They contain no simulation or measurement data, and each figure says so in its own labels or footer.

`fig3_1` carries the two modal-excitation integrals of dissertation Eqs. (9) and (10), printed p. 16 / PDF p. 31: an impressed electric current reacts with the modal electric field, and an impressed magnetic current reacts with the modal magnetic field. The figure keeps the dissertation symbols (E_n, H_n, J^i, M^i, dτ) and writes each volume integral with a single integral sign. The field lines, the coupling-element shapes, and the J-type / M-type labels are drawn for this note and are not taken from a dissertation figure.

`fig1_2` plots the single-mode Chu expression Q = (ka)^-3 + (ka)^-1. Its two markers are computed in the generator at 800 MHz with *a* equal to half the diagonal of the 25 mm × 5 mm clearance (ka ≈ 0.21) and of the 115 mm × 50 mm ground plane that contains it (ka ≈ 1.05). The right-hand axis uses the matched VSWR 3:1 (-6 dB) relation, fractional bandwidth ≈ 2 / (√3 Q), valid for Q ≫ 1.

## Reproduction environment

The generator declares its exact NumPy, Matplotlib, and Pillow versions with PEP 723 metadata. Run:

```bash
uv run scripts/figures/generate_mobile_antenna_ch1_4.py
```

The script uses Matplotlib's bundled DejaVu Sans files, a fixed SVG hash salt, and timestamp-free SVG metadata so repeated runs produce identical assets. SVG text is exported as glyph outlines, so the labels look the same in browsers that do not have DejaVu Sans installed. `fig1_1` is written as a PNG, and its two WebP variants (720 and 1200 px wide) are resized from that PNG.
