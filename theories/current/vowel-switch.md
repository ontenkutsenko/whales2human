# NEW · Does another whale's coda change the listener's next coda vowel?

**Status: inconclusive under the frozen rule.** Owner [@ontenkutsenko](https://github.com/ontenkutsenko). Analysis by an AI agent (Claude Code). The plan below was committed and pushed before scoring (first commit on the branch). [Replay](../../experiments/README.md#vowel-switch).

## Result

A tag wearer almost never changes coda vowel from one coda to the next: **765 of 813** consecutive pairs (94%) keep the same vowel. Another whale's coda arriving in between did not measurably break that persistence.

| Sample (development dates) | Pairs | Switch after another coda | Switch without | Stratified difference (MH) | Date sign flip | Date bootstrap 95% |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Primary | 813 | 28/473 (5.9%) | 20/340 (5.9%) | **+0.010** | p = 0.44, 3/7 dates > 0 | [−0.011, +0.069] |
| Artefact guard (no other coda within 1 s of the second) | 563 | 17/223 (7.6%) | 20/340 (5.9%) | +0.025 | p = 0.22, 4/7 | [−0.001, +0.077] |
| Same coda type | 677 | 21/392 (5.4%) | 16/285 (5.6%) | +0.015 | p = 0.25, 3/7 | [−0.010, +0.080] |

- Within-stratum permutation p = 0.61. 30 of 35 date × gap strata were comparable.
- **One date carries the positive sign.** On 29 April 2014 only 4 of 47 pairs were exposed, and all 4 switches fell there (RD +0.50). Dropping that date gives a primary difference of +0.000. On the largest date (2 March 2015, 325 pairs) the difference was −0.007.
- **Decision.** The difference is positive, but it fails the sign-flip criterion and depends on one date. It is therefore **inconclusive**, not supported. The upper bootstrap bound limits the effect: on these recordings, hearing another whale raises the chance of a vowel switch by **at most about 7 percentage points** from a 6% base rate.
- **Deviation: the holdout could not be scored.** All 47 `sw103a` (2016) wearer codas have an empty `handv`, so it yielded 0 labelled pairs. The plan's count of about 35 did not check labels. No other change was made.
- **Independent check.** A separate pandas implementation reproduced 813 pairs, 473 exposed, 28/473 and 20/340. Its MH difference was +0.0105 against +0.0099; the gap comes from a different quantile convention.

**What would move this forward.** Vowel labels for *non-wearer* codas, so the test can ask whether the listener moves *toward the heard vowel* (a directional prediction with far more power than switch/no switch). More labelled dates, including 2016, as a real holdout. Tag depth (S06) as a state covariate, since vowel spectra may depend on depth.

---

## Pre-registered plan (unchanged)

## Why this question

Every open track and all 45 open PRs at the time of writing test **timing**: gaps, tempo, click counts, turn order. Beguš, Sprouse and colleagues showed that codas also differ in **spectral quality**. A human annotator can sort a tag wearer's codas into "a" and "i" coda vowels. No PR has used these vowel labels as an outcome.

So we ask about a recipient behaviour on a new acoustic dimension. When another whale's coda arrives between two of the tag wearer's codas, is the wearer's second coda more likely to **switch vowel** than when no other coda intervened, at the same time gap?

## Explanations and what they predict

| Explanation | Prediction |
| --- | --- |
| **Vowel accommodation (response).** Hearing another whale shifts the listener's vowel. | More switches after an intervening coda, beyond what the gap explains. |
| **Time and state drift.** Vowels drift with time, depth or posture, and other whales call more in some phases. | No difference once we compare at the same gap within a date. |
| **Recording artefact.** Another whale's clicks overlapping the wearer's coda contaminate the spectrum. | An apparent effect that disappears when other codas are kept away from the second coda. |

## Data (credited in SOURCES.md)

- **Vowel labels.** Project CETI `coda-vowel-phonology` at commit `be751b8`, file `codamd.csv`: the `codanum`, `whale`, `codatype` and `handv` columns (the human-annotated vowel, `a` or `i`, or empty). Only tag-wearer codas are labelled.
- **Timing.** S14 retagged dialogues (Assayag et al., `01abf1b`, SHA-256 `17b376…9856`). We use `codaNUM2018`, `REC`, `TsTo`, `Duration` and `Focal`. `codanum` equals `codaNUM2018`: all 1,375 vowel codas are present in S01's `DominicaCodas.csv`, with identical durations.
- **What the agent saw before this commit:** the vowel table's column names, label counts (focal a 745, i 397, unlabelled 233) and per-whale counts. Opportunity counts by exposure, *without* vowel values: 1,167 pairs on S01-era tags and 35 on `sw103a`. **No vowel value was compared with any exposure or time.**

## Splits

- **Development:** the seven development dates (the tags in `experiments/closing.py`).
- **Excluded:** the spent dates from 2015-04-01 (`sw091`, `sw097`, `sw100`, `sw115`, `sw133`, `sw134`), per the date rules.
- **Holdout:** `sw103a` on 12 April 2016, which is in no S01 analysis. It is small (about 35 pairs), so it is reported descriptively, with a direction check only.

## Unit and eligibility (fixed)

- A **pair** is two consecutive tag-wearer codas (`Focal` = 1) in the same `REC`, ordered by `TsTo`, with no other wearer coda between them. Both must have `handv` ∈ {a, i}. The onset-to-onset gap must be at most 60 s.
- **Exposed** if at least one non-wearer coda (`Focal` = 0) has its onset strictly between the two wearer onsets. Otherwise **unexposed**.
- **Outcome:** a switch, when the second coda's vowel differs from the first's.
- Unlabelled codas break a pair. We do not skip over them.

## Score (fixed)

1. **Primary.** Mantel–Haenszel risk difference in switch probability (exposed − unexposed), stratified by date × gap quintile. Quintile edges are computed from all development pairs' gaps, which does not use vowels. Strata lacking either group are dropped and their count reported.
2. **Uncertainty.** Each date gets its own stratified difference. We use an exact date sign flip (all 2^k patterns, two-sided) and a date-cluster bootstrap (2,000 draws, seed 0) for a 95% interval. We drop each date in turn.
3. **Artefact guard (secondary).** Repeat the primary analysis after reclassifying as *ambiguous* any exposed pair whose non-wearer coda overlaps the second wearer coda, or ends within 1 s of its onset. Ambiguous pairs are dropped.
4. **Type guard (secondary).** Restrict to pairs whose two codas have the same `codatype`, because vowel may covary with rhythm type.
5. **Within-recording permutation (secondary).** Shuffle exposure labels within date × gap-quintile strata 5,000 times and compare the primary difference with that null.

## Decision rule (fixed)

- **Supported (candidate):** the primary difference is > 0, the date sign flip gives p ≤ 0.05, it stays positive when any date is dropped, it keeps its sign under the artefact guard, and the holdout points the same way.
- **Refuted for this sample:** the primary difference is ≤ 0.
- **Inconclusive:** anything else. This includes a positive difference that fails significance, depends on one date, or disappears under the artefact guard.

With few dates the sign flip has limited resolution (7 dates give a minimum p of 2/128). That is a known power limit.

## What this cannot show

Roles are local labels, and an intervening coda was not necessarily addressed to the wearer. Vowels are annotations of tag recordings and may reflect the recording, not the whale's intention. This is association, not meaning.
