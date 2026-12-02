---
name: creator-program-builder
description: Design a creator programme for a D2C brand that gives a steady weekly supply of tested videos. Covers how many paid creators a month the ad spend needs, three ways to recruit (paid creators, commission affiliates, an ambassador form), two commission tiers checked against margin, a weekly winners loop in one group, usage rights, a competitor creator-share scan, ramp targets and the decisions the brand must make. Use for "creator programme", "affiliate programme", "how many creators do we need", "UGC at scale", "creator army".
---

# Creator programme builder

At real spend, a winning ad often tires within a few weeks (measure your own ad life; it varies by spend and audience size). Paid creator deals alone rarely keep up, and a brand that briefs creators one by one runs out of time before it runs out of budget. A programme fixes the supply side: many creators, recruited through different doors, paid in ways the margin can carry, all learning from the same weekly winners.

This skill produces a plan page and the numbers behind it. It does not find individual creators; use [`ugc-creator-shortlist`](https://github.com/vishant-art/ugc-creator-shortlist) for that.

## When to use

- A growth plan needs more new ads a week than the team can brief (pair with [`revenue-target-growth-plan`](https://github.com/vishant-art/revenue-target-growth-plan)).
- A brand has one or two creator ads live and competitors run most of theirs through creators.
- A founder asks about affiliates, ambassadors or "creator armies" seen on social media.

## Inputs you need

- How many creator winners you want live at once, how long a creator ad lasts at your spend, and the share of creator videos that become winners (from your own history; if none, use 1 in 4 or 1 in 5 and say so).
- What each order leaves before ads, per offer (from [`offer-break-even-per-order`](https://github.com/vishant-art/offer-break-even-per-order)). Commission comes out of this.
- The brand's store platform and payout options (for example Shopify Collabs, or an affiliate platform common in your market; in India, for example, Wishlink or HYPD).
- A creator-ad scan of 5-10 competitors from the Meta Ad Library: total ads loaded, partnership ads, number of different creators.
- Who at the brand can sign creators, send product and run a group chat.

## Method

### 1. Size paid creator volume

```
python3 scripts/creator_math.py volume --winners 3 --ad-life-days 21 --hit-rate 0.25
```
Write the reason in one line: "a creator ad lasts about 3 weeks at our spend and about 1 in 4 creator videos becomes a winner, so 18 new videos a month keep 3 creator winners live." Brief each month's batch 2-3 weeks before the videos are needed.

Each paid deal includes: one talking video in the buyers' language, the right to run it as a partnership ad for 60-90 days, and the raw footage so you can cut 2-3 versions. Add a few bigger creators only for a season where reach matters (weddings, gifting).

### 2. Show the gap with competitors

A bar per brand: share of its live ads that run through creators, and the number of different creators. Put the brand's own count last, in a warning colour. Note that counts cover the ads that loaded, and that affiliate creators mostly post organically, so the Ad Library understates affiliate use. Accounts that post almost nothing except brand ads are worth noting: creators who make ad videos for a fee or commission without needing a following.

### 3. Three ways in

Keep them separate at the start, with different offers and briefs:
- **Paid creators**: the deals from step 1, for ads.
- **Affiliates**: each gets a link and code and earns commission on every sale. No fixed cost.
- **Ambassadors**: a "Become a [brand] creator" form on the site (name, profile link, city, followers). Approved people get a free kit and join the affiliate tier.

### 4. Two tiers, checked against margin

- **Standard**: everyone starts here. Commission, free starter kit.
- **VIP**: the top 10 each month by sales on their code, videos posted and ad results. Higher commission, new launches first, first pick of paid briefs, a cash bonus for the month's top seller.

Before you write a rate on the page, run:
```
python3 scripts/creator_math.py commission --rates 10,15,20 \
  --offer "1 unit=899,439" --offer "Buy 1 Get 1=899,329" --min-keep 150
```
An affiliate order has no ad cost, but commission still comes out of what the order leaves. On thin offers (Buy 1 Get 1, deep discounts) the VIP rate can leave nothing. Set rates per offer or exclude thin offers from the top rate.

### 5. One group, one weekly loop

One community chat for all three groups, run by the brand or agency team. Every Monday: the 3 best videos of the week with the exact hook, format and product angle. Creators remake them in their own style and language. The team tests the new versions in ads; the winners become next Monday's examples. Draw this as a loop on the page.

### 6. One video, many places

The best affiliate videos become ads; the best ads go back to creators as briefs; winning videos go on the product page and into messaging campaigns. This only works with **written usage rights in every deal** (for example 90 days for ads, longer for the site).

### 7. Targets and asks

Three dated targets: the date the creator page and affiliate links go live (before the next stock or offer launch), the affiliate and ambassador count by month (for example 50, 150, 300), and VIP creators per month. Then the asks: commission rates the brand can afford per offer, which payout platform, starter kit contents and how many free kits a month, who runs the group day to day, who signs paid creators.

## Rules, with the reason for each

- **Only own or creator-licensed footage in ads.** Running another brand's video, even a great one, gets ads rejected for copyright, sometimes a whole batch at once in the middle of a scale-up.
- **Usage rights are written into every deal.** Without them a winning video cannot move to the site or be re-cut, and renewal becomes a negotiation at the worst time.
- **Commission is checked per offer.** One rate across all offers silently loses money on the thin ones.
- **Disclosure on every post.** Follow your market's advertising code (in India, ASCI's influencer guidelines: free product counts as a paid relationship, the label must be clear and on screen). Undisclosed creator posts are a legal risk for the brand.
- **No made-up experts.** Skip AI "doctor" pages and AI influencers for skincare or health claims: advertising regulators treat fake doctors as misleading, and trust is the product.
- **Big meme pages are a weak fit for most D2C beauty brands.** Their audiences skew away from the buyer and organic posts cannot be tracked to sales. If you test a page, run its post as a partnership ad so it is judged on store sales like any other ad.
- **Watch three reels before briefing anyone.** Confirm they speak on camera in the buyers' language. A list that has not been checked is a list of maybes.

## Common traps

- Promising "hundreds of creators" with no one named to run the group.
- Counting affiliate videos as ads before anyone has the rights to run them.
- Launching the creator form after the offer goes live; launch it before, so videos exist on day one.
- Paying VIP rates on Buy 1 Get 1 orders.
- Judging affiliates only on their own code sales; their best videos may earn more as ads.

## Worked example

Example brand (made up): a skincare brand with 1 creator ad live, wanting 3 creator winners at all times.
- Volume: 21-day life, 1 in 4 hit rate = 18 paid creator videos a month. Brief month one's 18 this week.
- Competitor scan of 6 brands: creator share from 20% to 70% of live ads; the brand is at 1 ad.
- Tiers: Standard 10% on single units and packs, VIP 15%. Buy 1 Get 1 leaves 329 per order; at 15% the brand keeps 194, at 20% only 149, under its 150 minimum (the script's Max % for that offer is 19.9%). The brand caps Buy 1 Get 1 at 10% for VIP too (keeps 239), because it is the thinnest offer.
- Loop: Monday winners shared in one group run by the agency.
- Targets: creator page live 2 weeks before the next launch; 50 affiliates in month one, 150 by month two, 300 by month three; 10 VIP each month.

## What good output looks like

A page in this order: the four-step strip (three ways in, two tiers, one group, use it everywhere); one band per step with a simple diagram on the left (recruitment tree, tier ladder, weekly loop, one-video-to-many-places hub) and the brand's version on the right; the competitor creator-share bars; the targets; the asks. Mark placeholder faces as placeholders. `templates/creator-program.html` is a starting layout with example data.
