"""2D HP lattice protein folding: exhaustive SAW enumeration + energies.

Model: a sequence of H (hydrophobic) / P (polar) residues folds as a
self-avoiding walk on the square lattice. Energy = -(number of H-H
contacts between non-consecutive positions). Ground states of short
sequences are found by complete enumeration -- no heuristics.
"""
import json, sys
from datetime import datetime, timezone

MOVES = [(1, 0), (-1, 0), (0, 1), (0, -1)]

# OEIS A001411: number of n-step self-avoiding walks, square lattice.
SAW_COUNTS = {1: 4, 2: 12, 3: 36, 4: 100, 5: 284, 6: 780, 7: 2172,
              8: 5916, 9: 16268, 10: 44100}

def saws(n_steps):
    """Yield every n-step SAW as a list of (x, y), starting at origin.
    Full enumeration (no symmetry reduction) so counts check vs A001411."""
    path = [(0, 0)]
    occ = {(0, 0)}
    def rec():
        if len(path) == n_steps + 1:
            yield list(path)
            return
        x, y = path[-1]
        for dx, dy in MOVES:
            p = (x + dx, y + dy)
            if p not in occ:
                occ.add(p)
                path.append(p)
                yield from rec()
                path.pop()
                occ.discard(p)
    yield from rec()

def energy(seq, walk):
    """E = -(H-H contacts between non-consecutive positions)."""
    pos_of = {p: i for i, p in enumerate(walk)}
    e = 0
    for i, p in enumerate(walk):
        if seq[i] != "H":
            continue
        x, y = p
        for dx, dy in MOVES:
            j = pos_of.get((x + dx, y + dy))
            if j is not None and j > i + 1 and seq[j] == "H":
                e -= 1
    return e

def ground_state(seq):
    """(min energy, number of walks achieving it, one example walk)."""
    best, count, ex = 0, 0, None
    for w in saws(len(seq) - 1):
        e = energy(seq, w)
        if e < best:
            best, count, ex = e, 1, w
        elif e == best:
            count += 1
    return best, count, ex

def designability(n):
    """For every HP sequence of length n: min energy + # optimal walks.
    Returns (n_unique_ground_state, {seq: (E, count)})."""
    from itertools import product
    unique, detail = 0, {}
    for tup in product("HP", repeat=n):
        seq = "".join(tup)
        e, c, _ = ground_state(seq)
        detail[seq] = (e, c)
        if c == 1 or True:
            pass
        # unique ground state modulo symmetries is refined later;
        # here count raw walks (symmetry reduction is a milestone)
    return detail

if __name__ == "__main__":
    n_saw = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    counts = {}
    for n in range(1, n_saw + 1):
        counts[n] = sum(1 for _ in saws(n))
    allH = {}
    for n in range(4, 10):
        e, c, _ = ground_state("H" * n)
        allH[n] = {"E": e, "walks": c}
    out = {"saw_counts": counts, "allH": allH,
           "updated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    print(json.dumps(out, indent=1))
    if len(sys.argv) > 2:
        with open(sys.argv[2], "w") as f:
            json.dump(out, f, indent=1)

def saws_sym(n_steps):
    """SAWs with first step East and second step East-or-North.
    At least one representative per rotation/reflection orbit, so ground
    state energies are exact with ~8x fewer walks."""
    if n_steps == 0:
        yield [(0, 0)]
        return
    if n_steps == 1:
        yield [(0, 0), (1, 0)]
        return
    path = [(0, 0), (1, 0)]
    occ = {(0, 0), (1, 0)}
    def rec():
        if len(path) == n_steps + 1:
            yield list(path)
            return
        x, y = path[-1]
        for dx, dy in MOVES:
            p = (x + dx, y + dy)
            if p not in occ:
                occ.add(p)
                path.append(p)
                yield from rec()
                path.pop()
                occ.discard(p)
    for s2 in ((2, 0), (1, 1)):
        occ.add(s2)
        path.append(s2)
        yield from rec()
        path.pop()
        occ.discard(s2)

def ground_state_sym(seq):
    """(min energy, # optimal sym-walks, example) via symmetry reduction."""
    best, count, ex = 0, 0, None
    for w in saws_sym(len(seq) - 1):
        e = energy(seq, w)
        if e < best:
            best, count, ex = e, 1, w
        elif e == best:
            count += 1
    return best, count, ex
