#!/usr/bin/env bash
# Builds the topic lecture notes and copies each PDF into its topic folder.
# Usage:  ./build.sh                 (all topics)
#         ./build.sh 05_curve_fitting.tex   (one topic)
# Needs pdflatex (TeX Live). Temporary files go to a temp dir, not into the topic folders.
set -euo pipefail
cd "$(dirname "$0")"
BUILD="${BUILD_DIR:-$(mktemp -d)}"
mkdir -p "$BUILD"
declare -A DEST=(
  [01_nonlinear_equations]="01_Nonlinear_Equations"
  [02_nonlinear_systems]="02_Nonlinear_Systems"
  [03_linear_systems]="03_Linear_Systems"
  [04_interpolation]="04_Interpolation"
  [05_curve_fitting]="05_Curve_Fitting"
  [06_numerical_differentiation]="06_Numerical_Differentiation"
  [07_numerical_integration]="07_Numerical_Integration"
  [08_initial_value_problems]="08_Initial_Value_Problems"
  [calculator_steps]="00_Course_Info"
  [simple_formulas]="00_Course_Info"
)
files=("$@")
[ ${#files[@]} -eq 0 ] && files=(0*.tex calculator_steps.tex simple_formulas.tex)
for tex in "${files[@]}"; do
  name="$(basename "${tex%.tex}")"
  dest="${DEST[$name]:?unknown topic file $tex}"
  for pass in 1 2 3; do   # 3rd pass: the contents list itself shifts the page numbers
    if ! pdflatex -interaction=nonstopmode -halt-on-error -output-directory "$BUILD" "$name.tex" > "$BUILD/$name.stdout" 2>&1; then
      echo "FAILED: $name (pass $pass) -- see $BUILD/$name.log"; grep -m5 -A3 '^!' "$BUILD/$name.log" || true; exit 1
    fi
  done
  out="${dest}_Lecture_Notes.pdf"
  if [ "$name" = calculator_steps ]; then out="Calculator_Steps.pdf"; fi
  if [ "$name" = simple_formulas ]; then out="Simple_Formulas.pdf"; fi
  cp "$BUILD/$name.pdf" "../$dest/$out"
  echo "OK  $name -> $dest/$out ($(pdfinfo "$BUILD/$name.pdf" | awk '/^Pages:/{print $2}') pages)"
  # boxes taller than a page are the only ones that may be split (see math373notes.sty)
  grep '^M373SPLIT: ' "$BUILD/$name.log" | sed 's/^M373SPLIT: /    note: box split across pages: /' || true
done

# The website (index.html and notes/) shows the PDFs as pictures: redraw the ones just built.
names=(); for tex in "${files[@]}"; do names+=("$(basename "${tex%.tex}")"); done
if python3 -c 'import pymupdf' 2>/dev/null; then
  python3 make_site.py "${names[@]}"
else
  echo "Website not updated: make_site.py needs PyMuPDF (pip install pymupdf)"
fi
