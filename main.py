from _heapq import heappush, heappop
from itertools import islice
from os import listdir
import sys

def solve(data):
    push, pop = heappush, heappop
    it = iter(list(map(int, data.split())))
    out = []
    ap = out.append
    for _ in range(next(it)):
        n, m, s = next(it), next(it), next(it)
        if s == n or not m:
            next(islice(it, s + 3 * m - 1, None), None)
            ap(f"{n if s == n else s} 0")
            continue
        adj = [[] for _ in range(n)]
        dist = [1 << 62] * n
        h = []
        for _ in range(s):
            x = next(it)
            dist[x] = x
            push(h, x)
        eit = islice(it, 3 * m)
        for u, v, w in zip(eit, eit, eit):
            if u != v:
                adj[u].append(w << 13 | v)
        cnt = tot = 0
        while h:
            e = pop(h)
            u = e & 8191
            if e != dist[u]:
                continue
            dist[u] = -1
            cnt += 1
            tot += e >> 13
            if cnt == n:
                break
            du = e & -8192
            for e in adj[u]:
                cand = du + e
                v = e & 8191
                if cand < dist[v]:
                    dist[v] = cand
                    push(h, cand)
        ap(f"{cnt} {tot}")
    return "\n".join(out) + "\n"

try:
    name = [x for x in listdir("/input") if x.endswith(".in")][0]
except Exception:
    sys.stdout.write(solve(sys.stdin.buffer.read()))
else:
    with open("/input/" + name, "rb") as f:
        data = f.read()
    with open("/output/" + name[:-3] + ".out", "wb") as f:
        f.write(solve(data).encode())
