import gc
import json
import os

gc.disable()


def kruskal(edges, p, total, cnt, need):
    for e in edges:
        a = (e >> 16) & 65535
        b = e & 65535
        while p[a] >= 0:
            gp = p[p[a]]
            if gp < 0:
                a = p[a]
                break
            p[a] = gp
            a = gp
        while p[b] >= 0:
            gp = p[p[b]]
            if gp < 0:
                b = p[b]
                break
            p[b] = gp
            b = gp
        if a != b:
            if p[a] > p[b]:
                a, b = b, a
            p[a] += p[b]
            p[b] = a
            total += e >> 32
            cnt += 1
            if cnt == need:
                break
    return total, cnt


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    nl = data.find(b"\n")
    head = data[:nl].split()
    n = int(head[0])
    m = int(head[1])
    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        nums = json.loads(b"[" + data.translate(_TBL)[:-1] + b"]")
        us = nums[2::3]
        vs = nums[3::3]
        ws = nums[4::3]
        p = [-1] * n
        need = n - 1
        total = 0
        cnt = 0
        target = n * (n.bit_length() + 9) // 3
        if m > target + (target >> 2):
            sample = ws[:: m // 8192 or 1]
            sample.sort()
            t = sample[len(sample) * target // m]
            if sample.count(t) > len(sample) // 50:
                # Many equal weights at the threshold: take all lighter
                # edges plus a capped slice of the equal ones first. Any
                # spanning tree found there has minimum total weight,
                # because every lighter edge was available to Kruskal.
                lt = [(w << 32) | (u << 16) | v
                      for u, v, w in zip(us, vs, ws) if w < t]
                lt.sort()
                total, cnt = kruskal(lt, p, total, cnt, need)
                if cnt < need:
                    eq = [(w << 32) | (u << 16) | v
                          for u, v, w in zip(us, vs, ws) if w == t]
                    cap = target - len(lt)
                    if cap < n:
                        cap = n
                    first = eq[:cap]
                    first.sort()
                    total, cnt = kruskal(first, p, total, cnt, need)
                    if cnt < need:
                        rest = eq[cap:]
                        rest.sort()
                        total, cnt = kruskal(rest, p, total, cnt, need)
                    if cnt < need:
                        gt = [(w << 32) | (u << 16) | v
                              for u, v, w in zip(us, vs, ws) if w > t]
                        gt.sort()
                        total, cnt = kruskal(gt, p, total, cnt, need)
            else:
                kept = [(w << 32) | (u << 16) | v
                        for u, v, w in zip(us, vs, ws) if w <= t]
                kept.sort()
                total, cnt = kruskal(kept, p, total, cnt, need)
                if cnt < need:
                    rest = [(w << 32) | (u << 16) | v
                            for u, v, w in zip(us, vs, ws) if w > t]
                    rest.sort()
                    total, cnt = kruskal(rest, p, total, cnt, need)
        else:
            edges = [(w << 32) | (u << 16) | v
                     for u, v, w in zip(us, vs, ws)]
            edges.sort()
            total, cnt = kruskal(edges, p, total, cnt, need)
        ans = total if cnt == need else -1
    fd = os.open("/output/" + name[:-2] + "out",
                 os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    os.write(fd, str(ans).encode() + b"\n")
    os.close(fd)
    os._exit(0)


_TBL = bytes.maketrans(b" \n", b",,")

main()
