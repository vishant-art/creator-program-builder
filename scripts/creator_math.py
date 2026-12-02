#!/usr/bin/env python3
"""Two checks for a creator programme.

1. Volume: how many paid creator videos a month keep enough creator winners live.
     new winners a month = winners_live x (30 / ad_life_days)
     videos a month      = new winners a month / hit_rate
     creators a month    = videos a month / videos_per_creator

2. Commission: what an affiliate order leaves after the commission, per offer.
     Give each offer as "label=price,left" where left is the money an order leaves
     before ads (from offer-break-even-per-order). An affiliate order has no ad cost,
     so commission must stay under `left` with room for the brand's profit.

Examples:
  python3 creator_math.py volume --winners 5 --ad-life-days 18 --hit-rate 0.22 --videos-per-creator 1
  python3 creator_math.py commission --rates 10,15,20 \\
      --offer "1 unit=899,439" --offer "Buy 1 Get 1=899,329" --offer "2-pack=1399,769" --min-keep 150

Standard library only.
"""
import argparse
import math
import sys


def volume(a):
    if a.ad_life_days <= 0 or not (0 < a.hit_rate <= 1) or a.videos_per_creator <= 0:
        sys.exit("--ad-life-days and --videos-per-creator must be above 0; --hit-rate between 0 and 1 (0.25 = 1 in 4).")
    per_month = a.winners * (30 / a.ad_life_days)
    videos = per_month / a.hit_rate
    creators = videos / a.videos_per_creator
    print(f"{a.winners:g} creator winners live, each lasting {a.ad_life_days:g} days")
    print(f"  -> {per_month:.1f} new creator winners needed a month")
    print(f"  -> at a {a.hit_rate:.0%} hit rate, {math.ceil(videos)} creator videos a month")
    print(f"  -> {math.ceil(creators)} paid creators a month at {a.videos_per_creator:g} video(s) each")
    print("Brief a month's batch 2-3 weeks before the videos are needed (shipping, filming, edits).")


def commission(a):
    try:
        rates = [float(r) for r in a.rates.split(",")]
    except ValueError:
        sys.exit(f"Bad --rates '{a.rates}'. Use numbers separated by commas, e.g. 10,15,20.")
    offers = []
    for o in a.offer:
        try:
            label, rest = o.split("=", 1)
            price, left = (float(x) for x in rest.split(","))
        except ValueError:
            sys.exit(f"Bad --offer '{o}'. Use \"label=price,left\".")
        if price <= 0:
            sys.exit(f"Bad --offer '{o}': price must be above 0.")
        offers.append((label.strip(), price, left))
    w = max(len(o[0]) for o in offers) + 2
    head = f"{'Offer':<{w}}{'Price':>8}{'Left':>8}" + "".join(f"{'@' + format(r, 'g') + '%':>12}" for r in rates) + f"{'Max %':>8}"
    print(head)
    print("-" * len(head))
    for label, price, left in offers:
        cells = ""
        for r in rates:
            keep = left - price * r / 100
            mark = "!" if keep < a.min_keep else " "
            cells += f"{keep:>11,.0f}{mark}"
        # Round down so the printed maximum never fails the minimum.
        max_pct = max(0.0, math.floor((left - a.min_keep) / price * 1000) / 10)
        print(f"{label:<{w}}{price:>8,.0f}{left:>8,.0f}{cells}{max_pct:>7.1f}%")
    print(f"\nCells show what the brand keeps per affiliate order after commission. '!' = under the {a.min_keep:,.0f} minimum.")
    print("Max % = highest commission that still keeps the minimum. Set tiers per offer, not one rate for all.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("volume", help="paid creator videos needed a month")
    v.add_argument("--winners", type=float, required=True, help="creator winners you want live at once")
    v.add_argument("--ad-life-days", type=float, required=True, help="days a winning creator ad lasts at your spend")
    v.add_argument("--hit-rate", type=float, required=True, help="share of creator videos that become winners (0.2 = 1 in 5)")
    v.add_argument("--videos-per-creator", type=float, default=1.0)
    c = sub.add_parser("commission", help="what an affiliate order leaves after commission")
    c.add_argument("--rates", default="10,15,20", help="commission %% rates to test")
    c.add_argument("--offer", action="append", required=True, help='"label=price,left_before_ads"')
    c.add_argument("--min-keep", type=float, default=0.0, help="minimum the brand must keep per order")
    a = ap.parse_args()
    volume(a) if a.cmd == "volume" else commission(a)


if __name__ == "__main__":
    main()
