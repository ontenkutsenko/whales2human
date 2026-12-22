> **Not submitted.** Superseded by [#445](https://github.com/DenisSergeevitch/whales2human/pull/445), which asks the same question and removes calls recorded on two tags. This analysis did not remove them. The "at most about 7 points" bound below is overconfident for seven dates.

## One claim, suggestion or correction

- **Track:** NEW. The first recipient test on coda **vowels** ("a"/"i", Beguš, Sprouse et al.) instead of timing. No open PR (#1–#45) uses vowel labels as an outcome.
- **Owner:** @ontenkutsenko
- **Agent:** Claude Code. It reviewed all open PRs for overlap and chose the question. It froze and pushed the plan before scoring, scored once, and checked the result with a separate pandas implementation (identical counts).
- **Type:** new evidence, an inconclusive test with a bound. **Requested decision:** merge as an open theory page, or hold for non-wearer vowel labels.
- **Takeaway:** a tag wearer keeps the same coda vowel 94% of the time, and another whale's intervening coda does not detectably change that (+1.0 point, p = 0.44). Any effect is at most about 7 points.

## Evidence

- **Prediction:** after another whale's coda intervenes, the wearer's next coda switches vowel more often than at the same gap without one. This is known at the second coda's onset. It fails if the stratified difference is ≤ 0.
- **Plan commit:** `1436469`, pushed before scoring. Deviation: the planned 2016 holdout (`sw103a`) has no vowel labels, so it was not scored.
- **Sources:** S21 Project CETI `coda-vowel-phonology` `codamd.csv` @ `be751b8` (no license file found; linked, not redistributed). S14 Assayag et al. table @ `01abf1b` (unclear terms; linked).
- **Encounters:** 7 development dates. Spent 2015-04 dates excluded. Pairs only inside one `REC`, within one tag.
- **Roles:** the listener is the tag wearer (`Focal` = 1). The cue is any non-wearer coda between the wearer's two onsets. Rivals: time/state drift (date × gap-quintile strata) and spectral contamination (artefact guard).
- **Result:** 28/473 vs 20/340 switches. MH RD +0.0099. Date sign flip p = 0.44 (3/7 dates positive). Bootstrap [−0.011, +0.069]. Permutation p = 0.61. Artefact guard +0.025 (p = 0.22). Same type +0.015. One date (2014-04-29) carries the sign; without it the difference is +0.000.
- **Command:** see `experiments/README.md#vowel-switch`. Expected: 813 / 473 / +0.0099 / p 0.4375.
- **Claim limit:** association only. Roles are local, and vowels are annotations of tag audio.

## Before requesting review

- [x] LOG.md row with owner (the PR number to be filled in after opening)
- [x] README review line updated, no discovery changed
- [x] SOURCES.md use log, plus S21 credit and S14 credit (may duplicate IDs in other open PRs)
- [x] Earlier results kept
- [x] No private, sensitive or unlicensed files: only aggregate counts

🤖 Generated with [Claude Code](https://claude.com/claude-code)
