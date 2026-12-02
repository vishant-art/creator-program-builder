# creator-program-builder

Sets up paid creators, affiliates and ambassadors with commission checked against margin and a weekly winners loop.

A Claude Code skill. It is part of [cosmisk-skills](https://github.com/vishant-art/cosmisk-skills), a set of skills for running Meta ads for D2C brands. The lessons come from Smashed, our performance marketing agency. Published by [Cosmisk](https://cosmisk.com).

## Install

```bash
git clone https://github.com/vishant-art/creator-program-builder ~/.claude/skills/creator-program-builder
```

Start a new Claude Code session and the skill loads. To use it in one project only, clone it into that project's `.claude/skills/` folder.

## Needs

- Python 3 (standard library only) for the volume and commission checks.
- What each order leaves before ads, per offer (price minus product, shipping, fees and returns).
- Optional: the Meta Ad Library (free, in a browser) for the competitor creator-share scan.

## First run

```bash
cd ~/.claude/skills/creator-program-builder
python3 scripts/creator_math.py volume --winners 3 --ad-life-days 21 --hit-rate 0.25
python3 scripts/creator_math.py commission --rates 10,15,20 --offer "1 unit=899,439" --offer "Buy 1 Get 1=899,329" --min-keep 150
```

The first prints 4.3 new creator winners needed a month and 18 creator videos a month. The second prints what the brand keeps per affiliate order at 10%, 15% and 20% commission; Buy 1 Get 1 at 20% is marked "!" (149, under the 150 minimum) and its Max % is 19.9%. In Claude Code, say "build a creator programme for [brand]: how many creators do we need".

## Inside

- `SKILL.md`: the method and the rules, with the reason for each.
- `scripts/`: helper scripts. Run any of them with `--help` first.

## Use with care

Read the rules in SKILL.md and check what Claude produces before you use it. Example numbers are labelled as examples. Nothing here promises a result.

## Licence

MIT. See [LICENSE](LICENSE).
