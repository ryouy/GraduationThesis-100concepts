# APPROX-IA 2027 — English long abstract draft

English manuscript, two figures and one table. Public source release authorized by the author on 2027-01-01; **not submitted or accepted**.

- `paper_integrated.md`: integrated manuscript
- Section Markdown files: editable text
- `figures/`: empirical two-panel condition curves, W/S comparison, and provenance CSVs.
- `build.sh`: regenerate a LaTeX/PDF working preview using Pandoc and CairoSVG; verify layout and the four-page limit separately. The locally reviewed PDF is distributed separately; this repository stores source, not the PDF binary.

## Review status

The public GitHub repository and existing thesis permit authorship inference even if the submitted PDF contains no identifying text. The author must confirm the workshop's public-preprint, double-blind and overlapping-submission policy before submitting. Do not include this README or repository links in the anonymous review PDF. The study does not directly test approximative expressions or human judgments. Figures retain the original empirical plotted values; Figure 1 uses the high-resolution thesis SVG assets (individual legends retained).

## Build

Run `bash build.sh` from this directory with Pandoc, CairoSVG and a LaTeX installation. Review the resulting paper before submission.
