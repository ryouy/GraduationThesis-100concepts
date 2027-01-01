#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
python - <<'PY'
import cairosvg
for name in ('continuous_conditions','asymmetry'):
    cairosvg.svg2pdf(url=f'figures/{name}.svg',write_to=f'build/{name}.pdf')
PY
python - <<'PY'
from pathlib import Path
s=Path('paper_integrated.md').read_text()
title,body=s.split('\n',1)
s='---\ntitle: "'+title.removeprefix('# ')+'"\nauthor: Anonymous submission\ngeometry: margin=20mm\nfontsize: 10pt\nclassoption: twocolumn\n---\n'+body
s=s.replace('figures/continuous_conditions.svg','build/continuous_conditions.pdf').replace('figures/asymmetry.svg','build/asymmetry.pdf')
Path('build/manuscript.md').write_text(s)
PY
pandoc build/manuscript.md -f markdown+tex_math_dollars -s -t latex -o paper.tex
pandoc build/manuscript.md -f markdown+tex_math_dollars --pdf-engine=pdflatex -o paper.pdf
pdfinfo paper.pdf
