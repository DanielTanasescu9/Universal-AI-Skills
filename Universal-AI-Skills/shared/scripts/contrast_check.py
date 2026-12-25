#!/usr/bin/env python3
"""WCAG 2.x contrast checker for color pairs.

Usage:
  python scripts/contrast_check.py "#1a1a1a" "#ffffff"
  python scripts/contrast_check.py --pairs pairs.txt      # one "foreground background [label]" per line

Reports the contrast ratio and pass/fail for:
  - normal text, AA: 4.5:1  (AAA: 7:1)
  - large text (at least 24 px regular or about 18.66 px bold), AA: 3:1 (AAA: 4.5:1)
  - non-text UI components and graphics (WCAG 1.4.11), AA: 3:1
Colors: #rgb, #rrggbb. Transparent colors must be flattened onto their real background first.
"""
import argparse
import sys


def parse(c):
    c = c.strip().lstrip("#")
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    if len(c) != 6 or any(ch not in "0123456789abcdefABCDEF" for ch in c):
        raise ValueError(f"not a hex color: #{c}")
    return tuple(int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))


def luminance(rgb):
    def lin(v):
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(fg, bg):
    l1, l2 = sorted((luminance(parse(fg)), luminance(parse(bg))), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


def verdict(r):
    ok = lambda x: "pass" if r >= x else "FAIL"
    return (f"normal text AA {ok(4.5)} (AAA {ok(7)}) · large text AA {ok(3)} (AAA {ok(4.5)}) · "
            f"UI/graphics AA {ok(3)}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("colors", nargs="*", help="foreground background")
    ap.add_argument("--pairs", help="file with one 'fg bg [label]' per line")
    a = ap.parse_args()
    rows = []
    try:
        if a.pairs:
            for line in open(a.pairs, encoding="utf-8"):
                parts = line.split()
                if len(parts) >= 2 and not line.lstrip().startswith("//"):
                    rows.append((parts[0], parts[1], " ".join(parts[2:])))
        elif len(a.colors) == 2:
            rows.append((a.colors[0], a.colors[1], ""))
        else:
            ap.error("give two colors, or --pairs FILE")
        for fg, bg, label in rows:
            r = ratio(fg, bg)
            print(f"{fg} on {bg}{(' (' + label + ')') if label else ''}: {r:.2f}:1 · {verdict(r)}")
    except (ValueError, OSError) as e:
        print(f"input error: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
