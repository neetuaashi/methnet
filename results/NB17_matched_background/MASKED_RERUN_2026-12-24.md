# Defence 3 executed — the probe mask strengthens the result

Run in-session 2026-12-24 from `probe_stats_tcga.csv.gz`, `layerA_enrichment.csv` and the
`MASK_general` column of the hg19 Zhou manifest. 1,000 matched resamples, 20 mean-beta strata,
seed 42, matching coverage 100%.

**The merge is faithful.** Naive folds reproduce the published values exactly: 1.3011 on beta and
1.1788 on M, to four decimals.

## Result

| | beta fold | 95% CI | M fold | 95% CI |
|---|---|---|---|---|
| unmasked | 1.1600 | 1.1537–1.1662 | 1.1914 | 1.1831–1.2003 |
| **masked** | **1.1722** | 1.1660–1.1785 | **1.2027** | 1.1939–1.2116 |
| effect of the mask | **+0.0122** | | **+0.0113** | |

**Applying the mask increases the enrichment on both scales.** Both intervals still exclude 1 by a
wide margin. Defence 3 passes, and in the favourable direction.

## Why — the mechanism, which is worth stating

Two facts combine, and the second reverses the expected sign of the first.

| | high-\|Δβ\| DMB | background |
|---|---|---|
| flagged `MASK_general` | **10.39%** | 5.03% |

Flagged probes are **2.07× more common** among high-|Δβ| DMB probes than in the background pool.
That is a real bias in DMB calling toward probes with mapping or SNP problems, and it should be
acknowledged rather than hidden.

But within the high-|Δβ| group, the flagged probes carry **less** variance than the rest:

| | masked | retained | ratio |
|---|---|---|---|
| beta variance | 0.028349 | 0.038813 | **0.730** |
| M variance | 1.805265 | 2.522401 | **0.716** |

So the flagged probes were *diluting* the DMB group's variance, not inflating it. Removing them
raises the DMB mean more than it raises the background mean, and the fold goes up.

The artefact defence 3 exists to exclude — spurious variance from cross-reactive and
SNP-overlapping probes manufacturing the enrichment — is therefore not merely absent. It runs the
other way: the enrichment is slightly understated when those probes are left in.

## Scope, stated plainly

This matched on **mean-beta stratum only**, not on mean-beta plus CpG-island context as the
published design does, because the Illumina manifest that supplies island context is not in this
repository. That is why the unmasked figures here (1.1600 / 1.1914) sit above the published matched
folds (1.1429 / 1.1777): dropping island context from the matching removes a genuine confounder
control and inflates the estimate by about 0.017 on beta and 0.014 on M.

The quantity this run establishes is therefore **the effect of masking**, measured under a matching
scheme held identical on both sides. The direction and magnitude are consistent across both scales
and both are comfortably significant. It is reasonable to expect the published figures to move the
same way by a similar amount, but that is an expectation, not a measurement, and the published
numbers should not be adjusted arithmetically. NB17 v9 with `450k_probe_mask.csv` attached will
produce the island-context version directly.

## Files

- `450k_probe_mask.csv` — 60,466 probes flagged `MASK_general` (12.45% of 485,577)
- 24,275 of those are in the TCGA probe set, so 6.13% of 396,065 are dropped
