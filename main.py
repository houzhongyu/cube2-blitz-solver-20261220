import posix

def solve():
    fn = posix.listdir('/input')[0]
    lines = open('/input/' + fn, 'rb').read().splitlines()
    t = int(lines[0])
    mm = {b'U':0,b"U'":1,b'U2':2,b'R':3,b"R'":4,b'R2':5,b'F':6,b"F'":7,b'F2':8}
    am = (1, 3, 2, 1, 3, 2, 1, 3, 2)
    co = ((-1, 0, 2, 1), (-1, 3, 5, 4), (-1, 6, 8, 7))
    ans = [0] * t
    hard = []
    for i in range(t):
        p = lines[i + 1].split()
        n = int(p[0])
        if n <= 1:
            ans[i] = n
            continue
        sf = []; sa = []
        for j in range(1, n + 1):
            c = mm[p[j]]; f = c // 3; a = am[c]
            if sf and sf[-1] == f:
                na = (sa[-1] + a) & 3
                if na: sa[-1] = na
                else: sf.pop(); sa.pop()
            else:
                sf.append(f); sa.append(a)
        m = len(sf)
        if m <= 3: ans[i] = m
        elif m == 4:
            if sf[0] == sf[2] and sf[1] == sf[3] and sa[1] == 2 and sa[2] == 2:
                ans[i] = 2 if sa[0] == 2 and sa[3] == 2 else (3 if sa[0] == 2 or sa[3] == 2 else 4)
            else: ans[i] = 4
        else:
            hard.append((i, tuple(co[sf[k]][sa[k]] for k in range(m))))

    if not hard:
        open('/output/' + fn[:-2] + 'out', 'wb').write(('\n'.join(map(str, ans)) + '\n').encode())
        return

    def mk_q(cycles):
        tb = bytearray(range(256))
        for src, dst, d in cycles:
            for o in (0, 1, 2): tb[src * 3 + o] = dst * 3 + (o + d) % 3
        b1 = bytes(tb); b2 = b1.translate(b1); b3 = b2.translate(b1)
        return (b1, b3, b2)

    G = (mk_q(((1,0,0),(2,1,0),(3,2,0),(0,3,0))),
         mk_q(((5,1,2),(1,2,1),(6,5,1),(2,6,2))),
         mk_q(((4,0,2),(0,1,1),(5,4,1),(1,5,2))))
    M1 = G[0] + G[1] + G[2]
    M2f = tuple(
        tuple(a.translate(b) for a in G[f] for g in (0, 1, 2) if g != f for b in G[g])
        for f in (0, 1, 2)
    )
    M2 = M2f[0] + M2f[1] + M2f[2]
    M2not = (M2f[1] + M2f[2], M2f[0] + M2f[2], M2f[0] + M2f[1])
    S0 = bytes((0, 3, 6, 9, 12, 15, 18))

    uniq = {}; hst = []
    for idx, seq in hard:
        s = S0
        for c in seq: s = s.translate(M1[c])
        hst.append((idx, s))
        ml = len(seq); prev = uniq.get(s)
        if prev is None or ml < prev: uniq[s] = ml

    s1_by = tuple(tuple(map(S0.translate, G[f])) for f in (0, 1, 2))
    s1 = set(s1_by[0] + s1_by[1] + s1_by[2])
    s2_by = (
        tuple(x.translate(b) for f in (1, 2) for x in s1_by[f] for b in G[0]),
        tuple(x.translate(b) for f in (0, 2) for x in s1_by[f] for b in G[1]),
        tuple(x.translate(b) for f in (0, 1) for x in s1_by[f] for b in G[2]),
    )
    s2 = set(s2_by[0] + s2_by[1] + s2_by[2])
    s3 = set(); u3 = s3.update
    for f in (0, 1, 2):
        mf = M2not[f]
        for x in s1_by[f]: u3(map(x.translate, mf))
    s4 = set(); u4 = s4.update
    for f in (0, 1, 2):
        mf = M2not[f]
        for x in s2_by[f]: u4(map(x.translate, mf))

    isd = s4.isdisjoint
    memo = {}
    for st, ml in uniq.items():
        if st == S0: memo[st] = 0
        elif st in s1: memo[st] = 1
        elif st in s2: memo[st] = 2
        elif st in s3: memo[st] = 3
        elif st in s4: memo[st] = 4
        elif ml == 5: memo[st] = 5
        else:
            tr = st.translate
            if not isd(map(tr, M1)): memo[st] = 5
            elif ml == 6: memo[st] = 6
            else: memo[st] = 6 if not isd(map(tr, M2)) else 7

    for i, st in hst: ans[i] = memo[st]
    open('/output/' + fn[:-2] + 'out', 'wb').write(('\n'.join(map(str, ans)) + '\n').encode())

solve()
