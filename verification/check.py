"""Reproduce the numerical enclosures and two independent small-system checks."""
from math import comb
from mpmath import iv, mp

iv.dps = 40
mp.dps = 50
I = iv.mpf
r, a, k = I(999) / 1000, I(1) / 25, I(1267) / 1000
s = iv.sqrt(1-r*r)
p, q = (1-r)/2, (1-r)/(1+r)


def normal_score(t):
    # erf(t/sqrt(8)), with decreasing alternating terms on this input range.
    x = t/iv.sqrt(8)
    assert x*x < 3
    term = x
    partial = term
    for j in range(1, 61):
        # term_j / term_(j-1) = -x²(2j-1)/(j(2j+1))
        term *= -x*x*(2*j-1)/(j*(2*j+1))
        if j == 60:
            return 2*(partial + I([0, 1])*term)/iv.sqrt(iv.pi)
        partial += term


def initial():
    u = (1+s)*(1+iv.sqrt(s*s-a*a))
    affinity = (u+r*r)/(2*iv.sqrt(u))
    w = p+k*s*a/2
    fidelity = (iv.sqrt(p*w)+iv.sqrt((1-p)*(1-w)))**2
    assert 5027*iv.log(fidelity/affinity) > iv.log(2)
    print("Initial order certified for n >= 5027")


def binomial_cdf(n, j, prob):
    mass = (1-prob)**n
    total = mass
    for i in range(1, j+1):
        mass *= ((n-i+1)*prob)/(i*(1-prob))
        total += mass
    return total


def crossing():
    n = 10**6
    delta = I(1)/500
    for v, j in [(I(3), 541), (I(1)/2, 507)]:
        low = iv.sqrt(1-iv.exp(-v*v/(4*r)))-2*q
        high = iv.sqrt(1-iv.exp(-v*v/4))
        population = normal_score(k*v)
        assert low < high
        limit_bias = r*high
        margin = I("0.00225")
        if j == 541:
            assert limit_bias > I("0.944887") and population < I("0.942633")
            assert limit_bias-population > margin
        else:
            assert population-high > margin
        if j == 541:
            assert low > I("0.94495") and population < I("0.94264")
        else:
            assert high < I("0.24615") and population > I("0.24856")
        z = v/iv.sqrt(n)
        assert z < a
        midpoint = iv.sqrt(r*r+z*z/4)
        transverse = r*z/(2*midpoint)
        lam2 = 1-transverse**2
        radius = midpoint/iv.sqrt(lam2)
        bias = radius*iv.sqrt(1-lam2**n)
        assert 0 < radius and radius < 1
        if j == 541:
            assert I("0.94488") < bias and bias < I("0.94490")
        else:
            assert I("0.24589") < bias and bias < I("0.24591")
        w = p+k*s*z/2
        threshold = n*iv.log((1-p)/(1-w))/iv.log(w*(1-p)/(p*(1-w)))
        assert threshold > j and threshold < j+1
        distance = binomial_cdf(n, j, p)-binomial_cdf(n, j, w)
        o = (1+r/iv.sqrt(r*r+z*z))/2
        f = 1-s*z*z/(2*(s+iv.sqrt(s*s-z*z)))
        lower = (1-iv.exp(-2*n*delta**2))*iv.sqrt(1-o**(n*995//1000))-2*q
        upper = iv.sqrt(1-f**n)
        assert lower < upper
        if j == 541:
            assert lower > I("0.94413") and distance < I("0.93220")
        else:
            assert upper < I("0.24615") and distance > I("0.24685")
        print("Interval inequalities passed at count threshold", j)


def tensor(A, B):
    return mp.matrix(
        [[A[i//B.rows, j//B.cols]*B[i%B.rows, j%B.cols]
          for j in range(A.cols*B.cols)] for i in range(A.rows*B.rows)])


def tensor_power(A, n):
    result = mp.eye(1)
    for _ in range(n):
        result = tensor(result, A)
    return result


def half_norm(A):
    return sum(abs(x) for x in mp.eigsy(A, eigvals_only=True))/2


def small_spins():
    # Reconstruct every spin block directly, without highest-weight replacement.
    R = mp.mpf("0.8")
    z = mp.mpf("0.31")
    for n in (2, 3, 4):
        ref = mp.diag([(1+R)/2, (1-R)/2])
        tilted = ref + z*mp.matrix([[0, 1], [1, 0]])/2
        exact = half_norm(tensor_power(ref, n)-tensor_power(tilted, n))
        sectors = mp.mpf(0)
        for l in range(n//2+1):
            m = n-2*l
            mult = comb(n, l)-(comb(n, l-1) if l else 0)
            Jz = mp.diag([mp.mpf(m)/2-i for i in range(m+1)])
            Jx = mp.zeros(m+1)
            for i in range(m):
                Jx[i, i+1] = Jx[i+1, i] = mp.sqrt((i+1)*(m-i))/2

            def block(x):
                length = mp.sqrt(R**2+x**2)
                axis = (R*Jz+x*Jx)/length
                scale = (mp.sqrt(1-length**2)/2)**n
                return scale*mp.expm(2*mp.atanh(length)*axis)

            sectors += mult*half_norm(block(0)-block(z))
        assert abs(exact-sectors) < mp.mpf("1e-35")
    print("Dense and spin-sector distances agree for n = 2, 3, 4")


def score_check():
    # A genuinely joint measurement: a rotated Bell basis on two copies.
    ref = mp.diag([mp.mpf("0.94"), mp.mpf("0.06")])
    X = mp.matrix([[0, 1], [1, 0]])
    H = X/2
    z = mp.mpf("0.03")
    null = tensor(ref, ref)
    derivative = tensor(H, ref)+tensor(ref, H)
    alt = tensor_power(ref+z*H, 2)
    basis = mp.matrix([[1, 0, 0, 1], [0, 1, 1, 0],
                       [0, 1, -1, 0], [1, 0, 0, -1]])/mp.sqrt(2)
    angle = mp.mpf("0.5")
    C, S = mp.cos(angle), mp.sin(angle)
    rot = mp.eye(4)
    rot[0, 0] = rot[1, 1] = C
    rot[0, 1], rot[1, 0] = S, -S
    basis = basis*rot
    info = residual = 0
    for i in range(4):
        v = basis[:, i]
        prob = (v.T*null*v)[0]
        score = (v.T*derivative*v)[0]/prob
        remainder = (v.T*alt*v)[0]/prob-1-z*score
        info += prob*score**2
        residual += prob*remainder**2
    assert 0 < info < 2
    assert 0 < residual <= (z**2/(1-mp.mpf("0.88")**2))**2
    print("Joint score and likelihood remainder checks passed")


if __name__ == "__main__":
    initial()
    crossing()
    small_spins()
    score_check()
