"""Sample size and sample-ratio checks for simple two-group experiments.

Standard library only. Normal-approximation formulas; for small samples,
clustered units, many arms or sequential designs use a dedicated tool.

  python scripts/sample_size.py props --p1 0.10 --p2 0.12
  python scripts/sample_size.py means --sd 15 --delta 5
  python scripts/sample_size.py srm --a 50421 --b 49002 [--ratio 0.5]

Options: --alpha (default 0.05, two-sided), --power (default 0.80).
Exit codes: 0 ok, 1 SRM detected (p < 0.001), 2 bad input.
"""
import argparse, math, sys
from statistics import NormalDist

Z = NormalDist()


def z_terms(alpha, power):
    if not (0 < alpha < 1 and 0 < power < 1):
        raise ValueError('alpha and power must be between 0 and 1')
    return Z.inv_cdf(1 - alpha / 2), Z.inv_cdf(power)


def n_props(p1, p2, alpha, power):
    if not (0 < p1 < 1 and 0 < p2 < 1) or p1 == p2:
        raise ValueError('p1 and p2 must be different proportions between 0 and 1')
    za, zb = z_terms(alpha, power)
    return math.ceil((za + zb) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p1 - p2) ** 2)


def n_means(sd, delta, alpha, power):
    if sd <= 0 or delta == 0:
        raise ValueError('sd must be > 0 and delta non-zero')
    za, zb = z_terms(alpha, power)
    return math.ceil(2 * (za + zb) ** 2 * sd ** 2 / delta ** 2)


def srm(a, b, ratio):
    if a < 0 or b < 0 or a + b == 0 or not 0 < ratio < 1:
        raise ValueError('counts must be >= 0 with a positive total; ratio between 0 and 1')
    n = a + b
    ea, eb = n * ratio, n * (1 - ratio)
    chi2 = (a - ea) ** 2 / ea + (b - eb) ** 2 / eb
    p = math.erfc(math.sqrt(chi2 / 2))  # chi-square, 1 degree of freedom
    return chi2, p


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('mode', choices=['props', 'means', 'srm'])
    ap.add_argument('--p1', type=float); ap.add_argument('--p2', type=float)
    ap.add_argument('--sd', type=float); ap.add_argument('--delta', type=float)
    ap.add_argument('--a', type=int); ap.add_argument('--b', type=int)
    ap.add_argument('--ratio', type=float, default=0.5, help='expected share in group A (srm)')
    ap.add_argument('--alpha', type=float, default=0.05)
    ap.add_argument('--power', type=float, default=0.80)
    a = ap.parse_args()
    try:
        if a.mode == 'props':
            if a.p1 is None or a.p2 is None: raise ValueError('--p1 and --p2 are required')
            n = n_props(a.p1, a.p2, a.alpha, a.power)
            print(f'per group: {n}  total: {2*n}  (two-sided alpha={a.alpha}, power={a.power}, '
                  f'p1={a.p1}, p2={a.p2}, absolute difference={abs(a.p2-a.p1):.4g})')
        elif a.mode == 'means':
            if a.sd is None or a.delta is None: raise ValueError('--sd and --delta are required')
            n = n_means(a.sd, a.delta, a.alpha, a.power)
            print(f'per group: {n}  total: {2*n}  (two-sided alpha={a.alpha}, power={a.power}, '
                  f'sd={a.sd}, delta={a.delta}, d={abs(a.delta)/a.sd:.3g})')
        else:
            if a.a is None or a.b is None: raise ValueError('--a and --b are required')
            chi2, p = srm(a.a, a.b, a.ratio)
            bad = p < 0.001
            print(f'observed share A: {a.a/(a.a+a.b):.4f}  expected: {a.ratio}  chi2={chi2:.2f}  p={p:.3g}  '
                  + ('SAMPLE RATIO MISMATCH: do not analyse results until the cause is found' if bad else 'no mismatch detected'))
            return 1 if bad else 0
    except ValueError as e:
        print('error:', e, file=sys.stderr); return 2
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
