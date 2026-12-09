import os, glob
from array import array

def solve(inp):
    out = []
    pos = 0
    n = len(inp)
    def readnum():
        nonlocal pos
        while pos < n and inp[pos] < 48:
            pos += 1
        v = 0
        while pos < n and inp[pos] > 47:
            v = v * 10 + (inp[pos] - 48)
            pos += 1
        return v
    T = readnum()
    for _ in range(T):
        R = readnum(); C = readnum()
        pos += 1
        W = C + 2
        grid = bytearray(b'#' * (W * (R + 2)))
        for r in range(R):
            start = pos; pos += C + 1
            row = W * (r + 1) + 1
            grid[row: row + C] = inp[start: start + C]
        s = e = -1
        for i, ch in enumerate(grid):
            if ch == 83: s = i
            elif ch == 69: e = i
        dist = array('i', [-1]) * (len(grid) // len(array('i',[-1]))) if False else None
        dist = array('i', bytes(4 * len(grid)))
        for i in range(len(grid)):
            dist[i] = -1
        dist[s] = 0
        frontier = array('i', [s])
        steps = 0
        found = False
        while frontier:
            steps += 1
            nxt = array('i')
            ap = nxt.append
            for c in frontier:
                cW = c - W
                if grid[cW] != 35 and dist[cW] < 0:
                    dist[cW] = steps
                    if cW == e: found=True; break
                    ap(cW)
                cW = c + W
                if grid[cW] != 35 and dist[cW] < 0:
                    dist[cW] = steps
                    if cW == e: found=True; break
                    ap(cW)
                cW = c - 1
                if grid[cW] != 35 and dist[cW] < 0:
                    dist[cW] = steps
                    if cW == e: found=True; break
                    ap(cW)
                cW = c + 1
                if grid[cW] != 35 and dist[cW] < 0:
                    dist[cW] = steps
                    if cW == e: found=True; break
                    ap(cW)
            if found: break
            frontier = nxt
        out.append(str(steps if found else -1))
    return ("\n".join(out) + "\n").encode()

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for path in sorted(glob.glob(os.path.join(in_dir, "*.in"))):
        with open(path, "rb") as f:
            data = f.read()
        fn = os.path.basename(path).rsplit(".", 1)[0]
        with open(os.path.join(out_dir, fn + ".out"), "wb") as f:
            f.write(solve(data))

main()
