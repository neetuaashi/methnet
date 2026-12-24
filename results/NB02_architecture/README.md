# NB02 — DMBs against 3-D chromatin architecture (real Hi-C, GSE35156)

Executed from `notebooks/NB02_dmb_architecture_COLAB_v5.ipynb`.
161 rows: 46 compartment tests (23 chromosomes x 2 cell types), 46 TAD-proximity,
23 A/B-switching (one per chromosome, H1 vs IMR90), 46 boundary-crossing.

## Verdicts at FDR q < 0.05, both nulls where two are computed

| analysis | significant | of |
|---|---|---|
| compartment B enrichment | **17** | 46 |
| TAD-boundary proximity | 1 | 46 |
| A/B compartment switching | 3 | 23 |
| boundary crossing by DMB blocks | 0 | 46 |

(On raw p the compartment count is 19; FDR removes two. The manuscript reports the
FDR figure.)

## The asymmetry, which is the actual finding

All 17 significant compartment tests are **IMR90**. None is H1.

| | toward B | toward A | survive both nulls (q < 0.05) |
|---|---|---|---|
| IMR90 | 23/23 | 0 | 17 |
| H1 | 13/23 | 10/23 | 0 |

In IMR90 every chromosome points to compartment B; in H1 the direction is close to
random and nothing survives. This is the partially-methylated-domain signature of the
differentiated cell line, not a general architectural organising principle, and it is
the reason the Discussion reads the compartment result cautiously.

## On the `direction` column

Every value reads `('enriched in B', 3)` rather than `enriched in B`. This comes from

```python
return label_hi if obs > null_mean else label_lo, v
```

which Python parses as `((label_hi if obs > null_mean else label_lo), v)` — the
conditional binds tighter than the comma. **The label itself is correct**; only a stray
`v` is bundled with it. An earlier review of this repository described the bug as
corrupting the direction assignment. It does not, and the 17-of-46 result does not
depend on fixing it. The fix is cosmetic: move `, v` out of the return, or drop it.
