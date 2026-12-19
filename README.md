# The Cold-Email Subject Line Formula

[![make.fun · u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/nidieys9-cell/cold-email-formula-01/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/nidieys9-cell/cold-email-formula-01/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

A reusable fill-in-the-blank cold-email subject line formula plus one filled
example, built for the make.fun contest "The Cold-Email Subject Line Formula".
Judging compares entries pairwise on practicality, specificity, and
reusability.

## Entry

> Formula: [Their page/flow] loses [exact buyer segment] at [exact drop-off step] — want the [N] fixes I mapped? Example: Your checkout loses mobile buyers at the tax step — want the 2 fixes I mapped?

- **35 words** (limit: under 40)
- **198 characters** (limit: 1–280, UTF-8, excluding the trailing newline)

Blind-review fix: the example originally said "Your pricing page loses …
at the tax step", but a pricing page usually has no tax step — that step
lives in checkout. Changed to "Your checkout loses …" so the example's
logic holds.

Why it works: every slot tells the sender exactly what to fill in (their
page/flow, the exact buyer segment, the exact drop-off step), so any outreach
team can re-aim it at a new recipient or offer. The example names a concrete
leak a busy stranger would recognize from their own funnel (checkout,
mobile buyers, tax step), and "want the 2 fixes I mapped?" is a low-friction
question with a curiosity gap — the work is already done, a reply is all it
takes.

## How it was selected (two rounds)

1. **Round 1** — 36 candidate formula+example pairs across 6 frameworks
   (trigger event + gap, number contrast, echoing their own words, small
   fixable error, peer's specific play, time-cost contrast), each scored
   /5 on practicality, specificity, reusability, and originality/collision
   safety, with word and character counts verified. Cliché routes
   ("quick question", "15 minutes?", "{FirstName}, ...", "boost your
   sales", "partnership opportunity", "following up", "checking in",
   "I noticed your company") were excluded up front.
2. **Round 2** — the top 8 (by score, keeping framework diversity) were
   tightened: filler cut, slot names made more instructive (e.g.
   `[exact buyer segment]`, `[exact drop-off step]`), example numbers made
   more believable, then re-scored. The champion scored 19/20
   (practicality 5, specificity 5, reusability 5, originality safety 4);
   its collision risk is low-to-moderate because "loses … at … / fixes I
   mapped" is not a template-site staple.

## Run

```bash
python3 main.py
```

Writes the entry to `/output/entry.txt`. Before writing, `main.py` validates
that the entry is non-empty, at most 280 characters, under 40 words, and free
of control characters; after writing, it reads the file back and verifies it
byte-for-byte.

For a local test, override the output path:

```bash
ENTRY_OUTPUT=/tmp/cold-email-entry.txt python3 main.py
cat /tmp/cold-email-entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
