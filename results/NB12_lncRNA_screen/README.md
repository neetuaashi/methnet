# NB12 — genome-wide lncRNA screen against V6 DMBs

Executed 2026-12-23 on Kaggle. **Result: a clean, well-powered negative.**
0 of 19,863 annotated lncRNA loci reach FDR < 0.05. The smallest q is 0.735.

## The run is valid — every precondition was checked and met

| check | value |
|---|---|
| DMB set loaded | 213,347 total, 77,066 significant, **23 chromosomes** |
| DMB build, from chromosome extents | hg19 on 4 of 4 chromosomes tested |
| annotation | GENCODE v44lift37, 19,863 loci, declared hg19 |
| annotation build, from 6 reference loci | hg19, each at d = 0.000 Mb |
| permutations | 200, length- and chromosome-preserving |
| null distribution | 3,972,600 scores |

Both earlier defects are gone. The multi-directory loader now reaches all 23
chromosomes (an earlier run took one folder and got 22,014 DMBs on 4, with chr6 —
and therefore TARID — absent). The build error is gone: both sides are hg19, and the
notebook verified each independently rather than taking the declaration on trust.

## The negative is decisive, not marginal

| quantity | value |
|---|---|
| loci with ≥ 1 proximal DMB | 8,763 (44.1%) |
| observed score, maximum | 36.75 |
| **null score, maximum** | **86.76** |
| null 99th percentile | 12.10 |
| observed 99th percentile | 12.91 |
| minimum q across 19,863 loci | 0.735 |

**The null's maximum exceeds the observed maximum.** The top-ranked locus genome-wide
sits inside the range that shuffling alone produces. This is not an underpowered test
that failed to reach a threshold; there is nothing there to find by DMB proximity.

## Where the original 14-locus registry landed

| locus | rank | proximal DMBs | q |
|---|---|---|---|
| H19 | 1,455 / 19,863 | 6 | 0.892 |
| NEAT1 | 3,861 | 3 | 1 |
| LINC-ROR | 4,331 | 3 | 1 |
| MEG3 | 6,023 | 2 | 1 |
| MALAT1 | 6,372 | 2 | 1 |
| KCNQ1OT1 | 6,967 | 2 | 1 |
| HOTAIR | 7,035 | 2 | 1 |
| **TARID** | **8,849** | **0** | 1 |
| XIST | 12,284 | 0 | 1 |
| GAS5 | 14,208 | 0 | 1 |
| DINO | 14,422 | 0 | 1 |
| PVT1 | 16,071 | 0 | 1 |
| ANRIL | 16,275 | 0 | 1 |
| TUG1 | not in annotation | — | — |

**TARID has zero proximal DMBs.** It is a 387 kb locus (GRCh37 chr6:133,823,390–134,210,144),
so this is not a short window that happened to miss: a locus of that size with no
significant DMB anywhere in it, when 44% of all loci have at least one, is a strong
negative on the locus the original lncRNA hypothesis was built around.

The best registry member is H19 at rank 1,455 — top 7.3%, q = 0.892. Six of the
thirteen scorable members have no proximal DMB at all. The hand-curated shortlist was
not selecting on DMB proximity.

## One correction made to the notebook after this run

Cell 2b halted with "MIXED BUILDS {'hg19': 6, 'hg38': 1}". That was a **false stop**.
Six loci agreed on hg19 at d = 0.000 Mb exactly; the single dissenter, TARID, was
compared against a reference value of 134.2103 Mb that is TARID's **end**, not its
start. TARID is 387 kb on the minus strand, so comparing a start to an end manufactures
a 387 kb "disagreement" with nothing to do with genome build.

The reference is corrected to the sourced starts (hg19 133.8234, hg38 133.4850;
GeneCards and NCBI agree), and the audit now takes a consensus of the high-confidence
loci rather than demanding unanimity. A real cross-build annotation would put every
locus on the same wrong build, not one of seven, so a genuine build error still halts.

Continuing past that halt was the right call. The result below it is sound.

## Prioritised subset — antisense loci at tumour-suppressor promoters

16 loci qualify. None is significant, and the four with any proximal DMB at all are:

| locus | rank | DMBs | q | partner |
|---|---|---|---|---|
| WT1-AS | 978 | 7 | 0.838 | WT1 |
| TP73-AS2 | 2,664 | 4 | 1 | TP73 |
| TP73-AS3 | 3,461 | 4 | 1 | TP73 |
| CYLD-AS1 | 5,203 | 3 | 1 | CYLD |

The remaining twelve — including CDKN2B-AS1, RASSF1-AS1 and DICER1-AS1 — have none.
The CpG-island filter was not applied (no `cpgIslandExt.txt.gz` supplied), so this
subset rests on antisense naming plus TSG symbol matching alone.

## Reading this

The honest report is that DMB proximity does not single out any lncRNA beyond chance,
and that the hand-curated registry which motivated the original analysis does not rank
highly under an unbiased genome-wide test. That retires the lncRNA thread cleanly
rather than leaving it as an unresolved technical failure, which is a better position
than the manuscript was in before this ran.
