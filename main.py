import os


def solve():
    fn = os.listdir('/input')[0]
    lines = open('/input/' + fn, 'rb').read().splitlines()
    t = int(lines[0])

    # 7-byte inverse corner representation: state[piece] = slot * 3 + orientation (0..20)
    def mk_q(cycles):
        tb = bytearray(range(256))
        for src, dst, d in cycles:
            for o in (0, 1, 2):
                tb[src * 3 + o] = dst * 3 + (o + d) % 3
        b1 = bytes(tb)
        b2 = b1.translate(b1)
        b3 = b2.translate(b1)
        return (b1, b3, b2)

    u = mk_q(((1, 0, 0), (2, 1, 0), (3, 2, 0), (0, 3, 0)))
    r = mk_q(((5, 1, 2), (1, 2, 1), (6, 5, 1), (2, 6, 2)))
    f = mk_q(((4, 0, 2), (0, 1, 1), (5, 4, 1), (1, 5, 2)))
    mv = {
        b'U': u[0], b"U'": u[1], b'U2': u[2],
        b'R': r[0], b"R'": r[1], b'R2': r[2],
        b'F': f[0], b"F'": f[1], b'F2': f[2],
    }
    m1 = u + r + f
    solved = bytes((0, 3, 6, 9, 12, 15, 18))

    # Plain BFS up to depth 4 from solved
    dist = {solved: 0}
    fr = [solved]
    for d in range(1, 5):
        nfr = []
        for s in fr:
            for tbl in m1:
                ns = s.translate(tbl)
                if ns not in dist:
                    dist[ns] = d
                    nfr.append(ns)
        fr = nfr

    out = []
    for i in range(1, t + 1):
        parts = lines[i].split()
        n = int(parts[0])
        st = solved
        for j in range(1, n + 1):
            st = st.translate(mv[parts[j]])
        d = dist.get(st)
        if d is not None:
            out.append(str(d))
            continue
        # Search depth 1 and 2 from scramble
        found = 7
        lvl1 = [st.translate(tbl) for tbl in m1]
        for s1 in lvl1:
            if s1 in dist:
                found = min(found, dist[s1] + 1)
        if found > 5:
            for s1 in lvl1:
                for tbl in m1:
                    s2 = s1.translate(tbl)
                    if s2 in dist:
                        found = min(found, dist[s2] + 2)
        out.append(str(found))

    open('/output/' + fn[:-2] + 'out', 'wb').write(('\n'.join(out) + '\n').encode())


solve()
