#!/usr/bin/env python3
"""Per-tier unit economics: what actually reaches you from each sale, and whether it covers its costs.

Usage:  python scripts/unit_economics.py input.json [--markdown]

Input JSON (all money in one currency, per billing period; omit a field to use its default):
{
  "currency": "EUR",
  "fixed_costs_per_period": 300,          # hosting base, tools, your own salary target if wanted
  "tiers": [
    {
      "name": "Pro",
      "price": 19.0,                      # what the customer is charged
      "price_includes_vat": true,         # EU consumer prices must include VAT
      "vat_rate": 0.25,                   # buyer-country rate; 0 if not applicable / B2B reverse charge
      "payment_fee_pct": 0.029,           # look up the current rate and record the date
      "payment_fee_fixed": 0.25,
      "platform_fee_pct": 0.0,            # marketplace / merchant-of-record fee, on the charged amount
      "refund_rate": 0.03,                # share of sales refunded (fees assumed NOT returned)
      "variable_cost": 2.0                # per customer per period: AI tokens, storage, support time
    }
  ]
}
Outputs the waterfall per tier, contribution margin, break-even customers and a sensitivity table.
Every result is a calculation from your inputs; it is only as good as they are.
"""
import argparse
import json
import sys

DEFAULTS = {"price_includes_vat": True, "vat_rate": 0.0, "payment_fee_pct": 0.0, "payment_fee_fixed": 0.0,
            "platform_fee_pct": 0.0, "refund_rate": 0.0, "variable_cost": 0.0}


def economics(t):
    t = {**DEFAULTS, **t}
    for k in ("vat_rate", "payment_fee_pct", "platform_fee_pct", "refund_rate"):
        if not 0 <= t[k] < 1:
            raise ValueError(f"{t.get('name')}: {k} must be a fraction between 0 and 1 (e.g. 0.25 for 25%)")
    if t["price"] < 0:
        raise ValueError(f"{t.get('name')}: price must not be negative")
    charged = t["price"] if t["price_includes_vat"] else t["price"] * (1 + t["vat_rate"])
    ex_vat = charged / (1 + t["vat_rate"])
    vat = charged - ex_vat
    payment_fee = charged * t["payment_fee_pct"] + t["payment_fee_fixed"]
    platform_fee = charged * t["platform_fee_pct"]
    refunds = ex_vat * t["refund_rate"]          # VAT is refunded too; processing fees usually are not
    net = ex_vat - payment_fee - platform_fee - refunds
    contribution = net - t["variable_cost"]
    return {"name": t.get("name", "?"), "charged": charged, "vat": vat, "ex_vat": ex_vat,
            "payment_fee": payment_fee, "platform_fee": platform_fee, "refunds": refunds,
            "net_proceeds": net, "variable_cost": t["variable_cost"], "contribution": contribution,
            "margin_pct": (contribution / ex_vat * 100) if ex_vat else 0.0}


def sensitivity(t):
    rows = []
    cases = [("base", {}), ("price -20%", {"price": t["price"] * 0.8}), ("price +20%", {"price": t["price"] * 1.2}),
             ("refunds x2", {"refund_rate": min(0.99, t.get("refund_rate", 0) * 2)}),
             ("variable cost x2", {"variable_cost": t.get("variable_cost", 0) * 2})]
    for label, change in cases:
        rows.append((label, economics({**t, **change})["contribution"]))
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    a = ap.parse_args()
    try:
        data = json.loads(open(a.input, encoding="utf-8").read())
        cur = data.get("currency", "")
        fixed = float(data.get("fixed_costs_per_period", 0))
        results = [economics(t) for t in data["tiers"]]
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"input error: {e}", file=sys.stderr)
        return 2

    f = lambda x: f"{x:,.2f}"
    print(f"## Unit economics per customer per period ({cur})\n")
    cols = ["charged", "vat", "ex_vat", "payment_fee", "platform_fee", "refunds", "net_proceeds",
            "variable_cost", "contribution"]
    print("| Line | " + " | ".join(r["name"] for r in results) + " |")
    print("|---|" + "---:|" * len(results))
    for c in cols:
        sign = "−" if c in ("vat", "payment_fee", "platform_fee", "refunds", "variable_cost") else ""
        print(f"| {sign}{c.replace('_', ' ')} | " + " | ".join(f(r[c]) for r in results) + " |")
    print("| contribution margin (of ex-VAT price) | " + " | ".join(f"{r['margin_pct']:.0f}%" for r in results) + " |")

    print("\n## Warnings")
    warned = False
    for r in results:
        if r["contribution"] <= 0:
            warned = True
            print(f"- **{r['name']}: negative or zero contribution ({f(r['contribution'])}).** "
                  "Every customer on this tier loses money. Raise the price, cut cost, or cap usage before scaling.")
        elif r["margin_pct"] < 50:
            warned = True
            print(f"- {r['name']}: contribution margin {r['margin_pct']:.0f}%. Thin for software; check usage-heavy customers.")
    if not warned:
        print("- none")

    if fixed:
        print(f"\n## Break-even (fixed costs {f(fixed)} per period)")
        for r in results:
            if r["contribution"] > 0:
                n = fixed / r["contribution"]
                print(f"- {r['name']}: {n:,.1f} paying customers per period if all were on this tier")
            else:
                print(f"- {r['name']}: never (contribution not positive)")

    print("\n## Sensitivity: contribution per customer")
    for t in data["tiers"]:
        print(f"- {t.get('name', '?')}: " + "; ".join(f"{label} {f(v)}" for label, v in sensitivity(t)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
