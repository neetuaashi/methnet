# Verbatim from 02-methylation-pipeline-hdac-path-fixed, Kaggle, cell 11.
# This is the authoritative CancerScore definition.

# ═══════════════════════════════════════════════════════════
# CANCER METHYLATION SCORING
# OncoScore  = mean β at oncogene promoter CpGs
# TSGScore   = mean β at TSG promoter CpGs
# CancerScore = TSGScore − OncoScore
#   (high = TSG silenced + oncogene active = cancer epigenotype)
# FIX: Added probe coverage reporting; 450K array has limited
#      coverage of registry CpGs (note in results)
# ═══════════════════════════════════════════════════════════

ONCO_CPGS = [
    # MYC (chr8)
    'cg14391737','cg06557006','cg04823999','cg02688206','cg21139312',
    # KRAS (chr12)
    'cg01802772','cg18823825','cg12819309','cg07280807',
    # EGFR (chr7)
    'cg02843114','cg14192888','cg09575897','cg17396017',
    # BRAF (chr7)
    'cg12583714','cg16623855','cg04982469',
    # ERBB2/HER2 (chr17)
    'cg26532498','cg12362395','cg08048187',
    # CCND1 (chr11)
    'cg09073127','cg21107498','cg15820659',
    # MET (chr7)
    'cg21163696','cg06932612',
    # MDM2 (chr12)
    'cg00536524','cg14633929',
    # CDK4 (chr12)
    'cg20759857','cg11522597',
    # MYCN (chr2) — medulloblastoma-relevant
    'cg18108654','cg03480648','cg10433802',
    # TERT (chr5)
    'cg11625005','cg02548501',
    # IDH1 (chr2)
    'cg06560335','cg13854294',
    # EZH2 (chr7)
    'cg06369167','cg16299502','cg09462028',
]

TSG_CPGS = [
    # TP53 (chr17)
    'cg07323992','cg14386821','cg25808798',
    # CDKN2A/p16 (chr9)
    'cg13084438','cg01730327','cg10673833','cg06895092','cg16575492',
    # PTEN (chr10)
    'cg23666630','cg13502878','cg09359890',
    # RB1 (chr13)
    'cg13718398','cg15816549','cg09916521',
    # BRCA1 (chr17)
    'cg08654018','cg21490561','cg01080497',
    # BRCA2 (chr13)
    'cg18512922','cg12333735',
    # APC (chr5)
    'cg17694130','cg08792669','cg16940027',
    # MLH1 (chr3)
    'cg00893372','cg03823876','cg01827781',
    # VHL (chr3)
    'cg09167159','cg10477244',
    # ATM (chr11)
    'cg25416611','cg09186735',
    # RASSF1A (chr3)
    'cg01017490','cg11695259','cg17418433','cg24695554',
    # CDH1/E-cadherin (chr16)
    'cg21870884','cg03303790','cg27297826',
    # CDKN2B/p15 (chr9)
    'cg18186496','cg24394183',
    # RUNX3 (chr1)
    'cg05607415','cg10393808',
    # MGMT (chr10)
    'cg12434587','cg02812949','cg09764073',
]

onco_set = set(c.lower() for c in ONCO_CPGS)
tsg_set  = set(c.lower() for c in TSG_CPGS)

onco_present = beta.index.intersection(list(onco_set))
tsg_present  = beta.index.intersection(list(tsg_set))

print(f"Oncogene CpGs : {len(onco_set)} in registry → {len(onco_present)} matched in 450K data")
print(f"TSG CpGs      : {len(tsg_set)} in registry → {len(tsg_present)} matched in 450K data")
if len(onco_present) < 10 or len(tsg_present) < 10:
    print("⚠️  Low probe coverage. Registry was designed for WGBS/EPIC arrays.")
    print("   OncoScore/TSGScore are EXPLORATORY — interpret with caution.")

onco_score = (beta.loc[onco_present].mean(axis=0)
              if len(onco_present) > 0 else pd.Series(np.nan, index=beta.columns))
tsg_score  = (beta.loc[tsg_present].mean(axis=0)
              if len(tsg_present)  > 0 else pd.Series(np.nan, index=beta.columns))
cancer_score = tsg_score - onco_score

def norm01(s):
    mn, mx = s.min(), s.max()
    return (s - mn) / (mx - mn + 1e-8)

cancer_score_norm = norm01(cancer_score)

print(f"\nOncoScore range  : [{onco_score.min():.4f}, {onco_score.max():.4f}]")
print(f"TSGScore range   : [{tsg_score.min():.4f},  {tsg_score.max():.4f}]")
print(f"CancerScore range: [{cancer_score.min():.4f}, {cancer_score.max():.4f}]")
print(f"CancerScore mean : {cancer_score.mean():.4f} (negative = OncoCpGs more methylated than TSG CpGs)")
