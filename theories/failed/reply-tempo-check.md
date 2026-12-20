# F05 · Does a whale's reply follow the tempo of the call it just heard?

**Verdict: drift-compatible, response not supported.** The call B had just heard helps predict B's coda length, but A's *next* call, which B could not yet have heard, helps more. Once the future call is known, the heard call adds almost nothing. A shared change of tempo explains the association as well as responding does.

| Model (out-of-date, 1,508 opportunities, 7 dates) | MSE of log duration |
| --- | ---: |
| M0 B's own previous coda | 0.0451 |
| M1 + A's heard coda | 0.0409 |
| M2 + A's next coda (not yet heard) | 0.0399 |
| M3 + both | 0.0396 |

- The heard call beats B's own history: M0 − M1 = **+0.0042**, a 9% reduction.
- The unheard future call beats it by more: M0 − M2 = **+0.0052**.
- Beyond the future call, the heard call adds M2 − M3 = **+0.0003**, under 1%. The pre-registered sensitivity windows ranged from −0.0003 to +0.0003.
- On the paired distance |b − A|, the future call was *closer* than the heard call on 5 of 7 dates. The mean over dates of d_fut − d_past was **−0.023**, with a date sign-flip p = 0.125, in the direction *against* responding.
- Same click count: A_past 926/1,508, A_fut 902/1,508, B_prev 1,231/1,508. By date the excess for the past call was p = 0.91 (sign flip).
- 2015-03-02 supplies 781 of the 1,508 opportunities. Dropping any one date leaves M2 − M3 between −0.0000 and +0.0004 and the paired mean negative.

Decision under the fixed rule: M1 beats M0, but the heard call does not beat the future control on the paired score. That is **inconclusive / drift-compatible**. We retire the prediction that, in S01, a reply's tempo tracks the heard call beyond what a shared drift predicts. Because the future control can itself contain A's reply to B (see the caveat below), this does not show that whales never match each other. It shows this sample cannot separate matching from co-drift.

**Deviation from plan.** Seven one-click rows (zero duration, so log length is undefined) were excluded after the first run failed on them. No other change was made. Everything below is the plan text as committed before scoring (see the first commit on this branch).

**Independent check.** A second implementation in pandas and NumPy (no shared code, no duplicate removal) found 1,577 opportunities against 1,576 for the primary script without dedupe. The one-case difference comes from how ties in onset order are broken. It gave MSEs of 0.0439 / 0.0399 / 0.0384 / 0.0383 for M0–M3, the same ordering, and the same sign on every date. Reproduce with `python3 -I experiments/reply_tempo.py --dominica "$D/S01/sperm-whale-dialogues.csv" --sensitivity`.

**Next decisive test.** Add movement (S06 depth and pitch) for both animals as the shared-state covariate. Alternatively, find a recording where A's next call is known to start before B's call could have reached A (separation known from localization). That future call then cannot be a reply to B and is a clean drift control.

---

## Pre-registered plan (unchanged)

## Question

When whale B starts a coda shortly after whale A's coda, does A's last coda predict B's coda tempo (duration) and click count **beyond B's own previous coda**? And does it do so better than A's *next* coda, which B cannot have heard when it started?

Two explanations make different predictions:

- **Response (B tracks what it heard).** The A coda that came *before* B's onset adds information about B's coda beyond B's own history. It adds more than the A coda that comes after B's onset.
- **Shared drift.** Both animals change tempo together because of a shared situation (activity, depth, group state). Any nearby A coda helps equally, whether before or after B's onset. A past advantage of zero means drift is enough.

Caveat stated in advance: A's next coda can itself be a reply to B. Mutual matching makes the future control favour symmetry, so this test is **conservative** against the response hypothesis. A symmetric result does not refute responding. It means this data cannot separate responding from drift.

## Data and units

- [S01 Dominica dialogues](../../SOURCES.md#s01-dominica-dialogues), SHA-256 `1856c8bf…5da2`. Only the seven development dates in [the date rules](../../experiments/README.md#which-recordings-count). The six spent dates from 2015-04-01 are excluded.
- These dates were used by earlier launch analyses of other questions (endings, dive, paired starts). **The analyst has not looked at caller-to-caller tempo relationships in them.** Before writing this plan the agent counted only how many caller switches exist and how long the gaps are (1,773 switches, median gap 0.47 s). No outcome was viewed.
- Duplicate views. Following W01, drop a coda when an earlier-kept coda from a *different recorder on the same date* has equal `nClicks`, all gaps within 2 ms and an onset within 5 s after aligning by gap shape. Role labels are local to one `REC`, so pairs are only formed inside one `REC`.
- Unit of an opportunity: one B coda `b` (the target). Unit of uncertainty: the recording date (7 clusters).

## Eligibility (fixed)

For each coda `b` by whale B in a `REC`, sorted by onset `TsTo`:

1. `b_prev`: B's previous coda in the same `REC`, onset at most 60 s before `b`.
2. `a_past`: the latest coda by any other whale A in the same `REC` that **ended** before `b`'s onset, with that end at most 10 s before `b`'s onset. B could have heard all of it (propagation ignored; whales in a social unit are typically tens of metres apart, about 10–50 ms).
3. `a_fut`: the first coda by **the same whale A** whose onset is after `b`'s onset, at most 10 s later.
4. Abstain when any of the three is missing.

## Scores (fixed)

Outcome: `y = log(Duration of b)`. Secondary: same click count as `b`.

1. **Primary, leave-one-date-out regression.** Fit on six dates, predict the seventh, for:
   - M0 `y ~ log dur(b_prev)`
   - M1 M0 + `log dur(a_past)`
   - M2 M0 + `log dur(a_fut)`
   - M3 M0 + both

   Score is pooled out-of-date mean squared error (MSE). Report the MSE drop of M1 against M0 (does the heard call help?) and of M3 against M2 (does it help beyond the future control?).
2. **Paired closeness.** `d_past = |y − log dur(a_past)|` and `d_fut = |y − log dur(a_fut)|`. Report the mean of `d_fut − d_past` per date. Positive means the past A coda is closer.
3. **Click-count match.** Fraction of `b` whose `nClicks` equals `a_past`, `a_fut` and `b_prev`.

## Uncertainty and decision rule (fixed)

- Date-cluster sign flip on the paired difference: flip the sign of each date's mean difference, all 2^7 = 128 patterns, two-sided. Leave-one-date-out sensitivity for every score.
- **Supported (candidate)** if M3 beats M2 out of date, the mean `d_fut − d_past` > 0 with the sign-flip p ≤ 0.05 (the minimum achievable is 2/128 ≈ 0.016), and no single date reverses the conclusion when dropped.
- **Refuted for this sample** if M1 fails to beat M0, i.e. the heard call adds nothing beyond B's own previous coda.
- **Inconclusive / drift-compatible** otherwise, in particular if M1 beats M0 but M3 does not beat M2.

## Strongest competing explanation

A shared activity state changes both animals' tempo together, plus mutual matching after the fact. Neither can be excluded with S01 alone. Movement data (S06) would be the next control.

## What this cannot show

It cannot show identity: roles are local labels. It cannot show that B *heard* A. It cannot show meaning, and it cannot show causation. Seven dates is a small cluster count.
