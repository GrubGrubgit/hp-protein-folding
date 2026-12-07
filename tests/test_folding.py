"""Gates: SAW counts vs OEIS A001411; all-H ground energies; SVG shape;
sym-reduced energies match full enumeration."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from fold import saws, ground_state, SAW_COUNTS, ground_state_sym
from draw import draw_svg

def test_saw_counts():
    for n in range(1, 11):
        c = sum(1 for _ in saws(n))
        assert c == SAW_COUNTS[n], (n, c)

def test_allH_energies():
    for seq, want in [("HHHH", -1), ("HHHHH", -1), ("HHHHHH", -2),
                      ("HHHHHHH", -2), ("HHHHHHHH", -3), ("HHHHHHHHH", -4)]:
        e, _, _ = ground_state(seq)
        assert e == want, (seq, e)

def test_sym_matches_full():
    for n in range(4, 10):
        seq = "H" * n
        e1, _, _ = ground_state(seq)
        e2, _, _ = ground_state_sym(seq)
        assert e1 == e2, (n, e1, e2)

def test_draw_shape():
    seq = "HPH"
    walk = [(0, 0), (1, 0), (1, 1)]
    svg = draw_svg(seq, walk)
    assert svg.count("<circle") == 4, svg
    assert "<polyline" in svg and svg.startswith("<svg")

if __name__ == "__main__":
    test_saw_counts()
    test_allH_energies()
    test_sym_matches_full()
    test_draw_shape()
    print("test_folding: EXIT 0")
