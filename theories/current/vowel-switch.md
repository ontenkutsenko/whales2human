# NEW · Does another whale's coda change the listener's next coda vowel?

**Status: plan, committed before any vowel outcome was examined.** Owner [@ontenkutsenko](https://github.com/ontenkutsenko). Analysis by an AI agent (Claude Code).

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
