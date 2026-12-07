# hp-protein-folding

Exhaustive 2D HP lattice protein folding: conformation counts, ground
states, designability -- no heuristics. The killer feature: folds are
DRAWN (src/draw.py emits SVG), so the dashboard gets protein pictures.

Model: H/P sequence folds as a self-avoiding walk on the square lattice;
E = -(H-H contacts between non-consecutive positions).

Status (2026-12-07): H2 -- SAW counts n=1..10 reproduce OEIS A001411;
all-H ground energies N=4..9 match compact-rectangle optima
(-1,-1,-2,-2,-3,-4); symmetry reduction (first step East, second E-or-N,
exact for minima) reaches N=14 (E=-7, beats the 2x7 rectangle!) and N=16
(E=-9, the 4x4 compact optimum). Gate tests/test_folding.py EXIT 0
(includes sym-vs-full agreement N=4..9).

Next: designability scans (which sequences fold uniquely?); 3D cubic
lattice; dashboard fold gallery.

Run: python3 tests/test_folding.py (gate);
python3 src/fold.py 10 results/summary.json (counts + all-H);
python3 src/draw.py HHHHHHHHH results/example_fold.svg (picture)
