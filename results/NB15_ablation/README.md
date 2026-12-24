# NB15 — architecture ablation, complete (run 2026-12-23)

Twelve arms × three chromosomes (chr1, chr19, chr21) × three seeds = 108 fits, 85.2 min GPU.
300,000 windows subsampled per chromosome. Real Hi-C features (8 columns), HIC_DIM = 8.

## Reproduction gate

| | in-session | published | delta |
|---|---|---|---|
| chr1 full model | 0.8658 | 0.8848 | 0.0190 |
| chr19 full model | 0.8885 | 0.9123 | 0.0238 |

Both inside the 0.03 tolerance, but both short of published **in the same direction**,
consistent with the 20-epoch QUICK_MODE schedule rather than with a discrepancy in the data.

`H1 vs IMR90 features identical: False` on all three chromosomes — the two cell types received
genuinely different Hi-C arrays, which is the precondition for the cross-cell-type design to
mean anything.

## Result

| arm | chr1 | chr19 | chr21 | mean ± SD |
|---|---|---|---|---|
| full | 0.8689 | 0.8877 | 0.8229 | 0.8598 ± 0.0333 |
| **no architecture branch** | 0.8698 | 0.8882 | 0.8239 | **0.8607 ± 0.0331** |
| **architecture alone** | 0.1175 | 0.0024 | **−0.0741** | **0.0153 ± 0.0964** |
| local methylation alone | 0.8698 | 0.8883 | 0.8238 | 0.8606 ± 0.0332 |
| no CNN branch | 0.8360 | 0.8347 | 0.7687 | 0.8131 ± 0.0385 |
| no graph-convolution branch | 0.8264 | 0.8554 | 0.7755 | 0.8191 ± 0.0405 |
| no positional encoding | 0.8697 | 0.8876 | 0.8231 | 0.8601 ± 0.0333 |
| compartment only | 0.8696 | 0.8869 | 0.8230 | 0.8598 ± 0.0331 |
| insulation + boundary only | 0.8694 | 0.8872 | 0.8242 | 0.8603 ± 0.0325 |
| contact-weighted methylation only | 0.8698 | 0.8867 | 0.8224 | 0.8596 ± 0.0333 |
| compartment + insulation only | 0.8690 | 0.8867 | 0.8235 | 0.8598 ± 0.0326 |
| no local methylation branch | 0.1185 | 0.0013 | −0.0654 | 0.0182 ± 0.0931 |

The chr1 rows were resumed from the earlier partial run. They reconcile exactly with the values
already published in the manuscript (max discrepancy 0.0001 on rounding), confirming the resume
consumed the same data.

## What is new relative to the chr1-only result

**Removing the Hi-C branch improves r on all three chromosomes**, by 0.0010 / 0.0005 / 0.0010.
No single difference clears the per-seed noise floor of ~0.0015, but the sign is consistent in
all three, which is what eight uninformative inputs adding noise to a fusion layer would produce.
The honest statement is "worth nothing, and marginally worse than nothing."

**Architecture alone goes negative on chr21: −0.0741 ± 0.0048.** Trained on H1, it predicts IMR90
methylation slightly worse than chance. This is stronger than a null: what the branch fits does
not merely fail to transfer across cell types, it transfers with the wrong sign. The same holds
for `no_local` (−0.0654). The 0.0153 mean conceals this entirely — the per-chromosome values are
0.1175, 0.0024 and −0.0741, and the arm's between-chromosome SD (0.0964) is six times its mean.

**The two local branches swap rank between chromosomes.** On chr1 the graph branch costs more to
remove (0.043 against 0.033); on chr19 and chr21 the convolutional branch does (0.053 against
0.032, and 0.054 against 0.047). Neither ordering is a stable property and the chr1-only claim
should not have been stated as one.

**Between-chromosome spread dwarfs everything being measured.** Per-seed SDs are 0.0004–0.0048
(mean 0.0015); between-chromosome SDs are 0.0325–0.0405. chr21 is the hardest chromosome for
every arm (full 0.8229 against 0.8877 on chr19). Arms are therefore compared within chromosome,
where they are paired on identical data.

## A correction to the notebook's own verdict text

NB15's second verdict block prints: *"DMBs are defined from this model's divergence, so what the
DMB set represents also changes."*

**That does not apply to this manuscript.** DMBs here are 500-CpG windows where mean H1
methylation differs from IMR90 by more than the 99th percentile of a within-arm permutation null
(`ram_sig_99`). They are a direct methylation-difference statistic and are not derived from model
predictions at any point. The ablation result therefore has no downstream consequence for the DMB
definition or for the replication analyses built on it. The notebook's warning is boilerplate
written for a pipeline in which DMBs came from prediction residuals; it is not a finding about
this one and should not be acted on.

## Comparator correction

The notebook judges the −0.0008 delta against the between-chromosome SD (0.0333) and calls it
"within fold noise". That comparator is too loose: arms are paired within chromosome, so the
relevant noise floor is the per-seed SD of ~0.0015. The conclusion is unchanged — 0.0008 is
about half a seed SD — but stated against the right comparator it is a sharper result, because
the consistent sign across three chromosomes then becomes informative rather than invisible.
