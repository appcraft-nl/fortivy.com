"""Fortivy 24-month scenario model.

Run `python3 docs/finance/scenario_model.py` to print the tables used in
docs/business-plan.md. Every number here is a planning assumption: replace
the inputs with measured values after Gate A and re-run.
"""

from dataclasses import dataclass

MONTHS = 24
PAID_LAUNCH = 4  # phase 3: self-serve signup and billing go live
PARTNER_START = 7  # phase 4: partner programme
BUSINESS_TIER_START = 13  # phase 5: Business tier on sale

PRICE = {"essentials": 149, "professional": 499, "business": 1490}
# Variable cost per customer per month: servers, LLM, analyst minutes,
# Mollie/email/backups, and the amortised pentest for Business.
VARIABLE_COST = {"essentials": 21, "professional": 65, "business": 575}
PARTNER_NET = 0.70  # partners keep 25-35% of list price; 30% assumed
ANNUAL_DISCOUNT = 0.15

# Direct customers by tier, before and after the Business tier launches.
DIRECT_MIX_EARLY = {"essentials": 0.60, "professional": 0.40, "business": 0.0}
DIRECT_MIX_LATE = {"essentials": 0.55, "professional": 0.40, "business": 0.05}
PARTNER_MIX = {"essentials": 0.80, "professional": 0.20, "business": 0.0}

DESIGN_PARTNERS = 10
DESIGN_PARTNER_PAID_FROM = 7  # 6 months free from month 1

# Fixed monthly costs (EUR), excluding staff.
FIXED = {
    "infrastructure": 150,
    "lawyer retainer": 300,
    "accountant": 250,
    "insurance (PI + cyber)": 400,
    "tools and SaaS": 200,
}
ONE_OFF = {1: 1_000 + 7_500}  # BV setup + lawyer review of the contract set
ANALYST_RETAINER = 1_000  # freelance minimum from month 2, until the first hire
MARKETING_FROM_LAUNCH = 750
FOUNDER_PAY_FROM = 10
FOUNDER_PAY = 5_000  # monthly, employer cost

# Hires are triggered by MRR or customer count and stay on once made.
HIRES = [
    ("security engineer", lambda mrr, cust: mrr >= 15_000, 8_000),
    ("partner manager", lambda mrr, cust: mrr >= 30_000, 7_000),
    ("customer success (part-time)", lambda mrr, cust: cust >= 150, 3_000),
]


@dataclass
class Scenario:
    name: str
    checks_m12: int  # free exposure checks per month at month 12
    checks_m24: int
    signup: float  # check -> signup
    verify: float  # signup -> verified first scan
    convert: float  # first scan -> paid
    direct_per_month: float  # founder network and outbound sales
    design_partner_conversion: float
    partners_m12: int  # active partners
    partners_m24: int
    customers_per_partner: float  # new paying customers per partner per month
    churn: float  # monthly logo churn
    annual_share: float  # share of revenue on annual prepay


SCENARIOS = [
    Scenario("Low", 300, 600, 0.08, 0.25, 0.15, 1.0, 0.3, 2, 4, 0.5, 0.04, 0.20),
    Scenario("Base", 750, 1_500, 0.10, 0.30, 0.20, 1.5, 0.5, 3, 8, 0.75, 0.03, 0.25),
    # High is calibrated to the original plan: about 60 customers at M12, 250 at M24.
    Scenario("High", 1_200, 2_000, 0.10, 0.30, 0.20, 1.5, 0.7, 4, 8, 0.75, 0.02, 0.30),
]


def ramp(month: int, start: int, at12: float, at24: float) -> float:
    """Linear from 0 at `start` to `at12` at month 12, then to `at24` at month 24."""
    if month < start:
        return 0.0
    if month <= 12:
        return at12 * (month - start + 1) / (12 - start + 1)
    return at12 + (at24 - at12) * (month - 12) / 12


def run(s: Scenario) -> list[dict]:
    tiers = {"essentials": 0.0, "professional": 0.0, "business": 0.0}
    partner_tiers = {"essentials": 0.0, "professional": 0.0, "business": 0.0}
    hired: set[str] = set()
    cash = 0.0
    rows = []
    for m in range(1, MONTHS + 1):
        for book in (tiers, partner_tiers):
            for t in book:
                book[t] *= 1 - s.churn

        direct_new = 0.0
        if m >= PAID_LAUNCH:
            checks = ramp(m, PAID_LAUNCH, s.checks_m12, s.checks_m24)
            direct_new = checks * s.signup * s.verify * s.convert + s.direct_per_month
        mix = DIRECT_MIX_LATE if m >= BUSINESS_TIER_START else DIRECT_MIX_EARLY
        for t, share in mix.items():
            tiers[t] += direct_new * share
        if m == DESIGN_PARTNER_PAID_FROM:
            tiers["professional"] += DESIGN_PARTNERS * s.design_partner_conversion

        partners = ramp(m, PARTNER_START, s.partners_m12, s.partners_m24)
        partner_new = partners * s.customers_per_partner
        for t, share in PARTNER_MIX.items():
            partner_tiers[t] += partner_new * share

        list_mrr = sum(tiers[t] * PRICE[t] for t in tiers)
        partner_mrr = sum(partner_tiers[t] * PRICE[t] * PARTNER_NET for t in partner_tiers)
        mrr = (list_mrr + partner_mrr) * (1 - s.annual_share * ANNUAL_DISCOUNT)
        customers = sum(tiers.values()) + sum(partner_tiers.values())

        variable = sum((tiers[t] + partner_tiers[t]) * VARIABLE_COST[t] for t in tiers)
        for name, trigger, _ in HIRES:
            if trigger(mrr, customers):
                hired.add(name)
        staff = sum(cost for name, _, cost in HIRES if name in hired)
        if m >= 2 and "security engineer" not in hired:
            staff += ANALYST_RETAINER
        founder = FOUNDER_PAY if m >= FOUNDER_PAY_FROM else 0
        marketing = MARKETING_FROM_LAUNCH if m >= PAID_LAUNCH else 0
        costs = variable + sum(FIXED.values()) + ONE_OFF.get(m, 0) + staff + founder + marketing
        net = mrr - costs
        cash += net
        rows.append(
            {
                "month": m,
                "customers": customers,
                "mrr": mrr,
                "arpu": mrr / customers if customers else 0.0,
                "costs": costs,
                "net": net,
                "cash": cash,
                "hired": sorted(hired),
            }
        )
    return rows


def eur(x: float) -> str:
    return f"€{x:,.0f}" if x >= 0 else f"−€{-x:,.0f}"


def main() -> None:
    results = {s.name: run(s) for s in SCENARIOS}

    print("| Scenario | Customers M12 | MRR M12 | Customers M24 | MRR M24 | ARPU M24 "
          "| Lowest cumulative cash | Month net result turns positive |")
    print("| --- | --- | --- | --- | --- | --- | --- | --- |")
    for name, rows in results.items():
        r12, r24 = rows[11], rows[23]
        low = min(rows, key=lambda r: r["cash"])
        positive = next((r["month"] for r in rows if r["month"] >= FOUNDER_PAY_FROM and r["net"] > 0), None)
        print(f"| {name} | {r12['customers']:.0f} | {eur(r12['mrr'])} | {r24['customers']:.0f} "
              f"| {eur(r24['mrr'])} | {eur(r24['arpu'])} | {eur(low['cash'])} (M{low['month']}) "
              f"| {('M' + str(positive)) if positive else 'not within 24 months'} |")

    print()
    print("MRR by month (for the chart):")
    for name, rows in results.items():
        print(name, [round(r["mrr"] / 100) * 100 for r in rows])
    print()
    print("Cumulative cash by month:")
    for name, rows in results.items():
        print(name, [round(r["cash"] / 1000) for r in rows])
    print()
    for name, rows in results.items():
        print(name, "hires by M24:", ", ".join(rows[23]["hired"]) or "none")


if __name__ == "__main__":
    main()
