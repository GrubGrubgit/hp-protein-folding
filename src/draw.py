"""Render a fold (HP sequence + walk) as a standalone SVG picture."""

def draw_svg(seq, walk, scale=36, r=12):
    xs = [p[0] for p in walk]
    ys = [p[1] for p in walk]
    ox, oy = min(xs), min(ys)
    pts = [((x - ox) * scale + scale, (y - oy) * scale + scale) for x, y in walk]
    w = (max(xs) - ox + 2) * scale
    h = (max(ys) - oy + 2) * scale
    pl = " ".join("%d,%d" % p for p in pts)
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (w, h, w, h)]
    parts.append('<rect width="100%%" height="100%%" fill="white"/>')
    parts.append('<polyline points="%s" fill="none" stroke="#888" stroke-width="3"/>' % pl)
    for (cx, cy), a in zip(pts, seq):
        fill = "#111111" if a == "H" else "#ffffff"
        parts.append('<circle cx="%d" cy="%d" r="%d" fill="%s" stroke="#111111" stroke-width="2"/>' % (cx, cy, r, fill))
    nx, ny = pts[0]
    parts.append('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#d00" stroke-width="2"/>' % (nx, ny, r + 4))
    parts.append("</svg>")
    return chr(10).join(parts)

if __name__ == "__main__":
    import sys
    sys.path.insert(0, "src")
    from fold import ground_state
    seq = sys.argv[1] if len(sys.argv) > 1 else "HHHHHHHHH"
    e, c, w = ground_state(seq)
    svg = draw_svg(seq, w)
    out = sys.argv[2] if len(sys.argv) > 2 else "results/example_fold.svg"
    with open(out, "w") as f:
        f.write(svg)
    print("E=%d walks=%d -> %s" % (e, c, out))
