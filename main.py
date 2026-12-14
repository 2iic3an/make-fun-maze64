# 64-Maze Blitz: fastest exact shortest path per maze (BFS, exact).
# Flat padded grid + level-by-level BFS over integer cell indices.
# Padding with a wall border removes every bounds/modulo check from the
# inner loop; walls and visited cells share one bytearray (1 = blocked).
import os
from array import array


def solve(data):
    tok = data.split()
    if not tok:
        return b""
    t = int(tok[0])
    i = 1
    out = []
    # translation table: '#' -> 1 (blocked), everything else -> 0
    table = bytes(1 if b == 35 else 0 for b in range(256))
    for _ in range(t):
        r = int(tok[i]); c = int(tok[i + 1]); i += 2
        rows = tok[i:i + r]; i += r
        w = c + 2
        wall = b"#" * w
        grid = wall + b"".join(b"#" + row + b"#" for row in rows) + wall
        s = grid.index(83)  # 'S'
        e = grid.index(69)  # 'E'
        blocked = bytearray(grid.translate(table))
        blocked[s] = 1
        frontier = array("i", [s])
        dist = 0
        ans = -1
        while frontier:
            dist += 1
            nxt = array("i")
            append = nxt.append
            for p in frontier:
                q = p - 1
                if not blocked[q]:
                    if q == e:
                        ans = dist; frontier = None; break
                    blocked[q] = 1; append(q)
                q = p + 1
                if not blocked[q]:
                    if q == e:
                        ans = dist; frontier = None; break
                    blocked[q] = 1; append(q)
                q = p - w
                if not blocked[q]:
                    if q == e:
                        ans = dist; frontier = None; break
                    blocked[q] = 1; append(q)
                q = p + w
                if not blocked[q]:
                    if q == e:
                        ans = dist; frontier = None; break
                    blocked[q] = 1; append(q)
            else:
                frontier = nxt
                continue
            break
        out.append(str(ans))
    return ("\n".join(out) + "\n").encode()


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(indir)[0]
    with open(os.path.join(indir, name), "rb") as f:
        data = f.read()
    result = solve(data)
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, name.rsplit(".", 1)[0] + ".out"), "wb") as f:
        f.write(result)


if __name__ == "__main__":
    main()
