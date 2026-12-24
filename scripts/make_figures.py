#!/usr/bin/env python3
"""
Regenerate the manuscript figures that have no source notebook, directly from the
table CSVs in ../tables/.

Covers Figure 1, Figure 2, Figure 5b and Supplementary Figure S6. Each is rebuilt
with the problems identified in review already fixed:

  Figure 1   dot plot instead of a bar chart, so a focused y-range implies no zero
             baseline; the annotated
             autosomal range (0.848-0.912) matches Table 1, which the v19 text did not
  Figure 2   titled for differential methylation rather than "predicted" instability,
             matching the Methods 1.2 definition; panel D x-range limited to the data
  Figure 5b  the two "lncRNA vs TAD boundaries" rows distinguished (all calls vs
             insulation minima); p = 0.0000 rendered as p < 0.0001
  Figure S6  unchanged in substance; regenerated for a consistent style

Usage:  python3 make_figures.py [--outdir ../figures]
"""
import argparse, os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
TABLES = os.path.join(HERE, '..', 'tables')

# hg19 chromosome lengths (bp)
LEN = {'chr1':249250621,'chr2':243199373,'chr3':198022430,'chr4':191154276,
       'chr5':180915260,'chr6':171115067,'chr7':159138663,'chr8':146364022,
       'chr9':141213431,'chr10':135534747,'chr11':135006516,'chr12':133851895,
       'chr13':115169878,'chr14':107349540,'chr15':102531392,'chr16':90354753,
       'chr17':81195210,'chr18':78077248,'chr19':59128983,'chr20':63025520,
       'chr21':48129895,'chr22':51304566,'chrX':155270560,'chrY':59373566}

AUT = [f'chr{i}' for i in range(1, 23)]
BLUE, GREY, RED, ORANGE, PURPLE = '#3B6FA8', '#9A9A9A', '#C0504D', '#D98E32', '#7E57A8'

plt.rcParams.update({'figure.facecolor': 'white', 'axes.facecolor': '#F8F9FB',
                     'axes.grid': True, 'grid.alpha': 0.3, 'font.size': 10,
                     'pdf.fonttype': 42, 'savefig.dpi': 300})


def load_table1():
    df = pd.read_csv(os.path.join(TABLES, 'Table_01_performance_by_chromosome.csv'),
                     thousands=',')
    df['length_mb'] = df['Chrom'].map(LEN) / 1e6
    df['dmb_total'] = df['DMB-p sig'] + df['DMB-q sig']
    df['dmb_per_mb'] = df['dmb_total'] / df['length_mb']
    df['ct_per_mb'] = df['CT-sig (z>2.33)'] / df['length_mb']
    df['is_aut'] = df['Chrom'].isin(AUT)
    return df


def save(fig, stem, outdir):
    for ext in ('png', 'pdf'):
        fig.savefig(os.path.join(outdir, f'{stem}.{ext}'), bbox_inches='tight')
    plt.close(fig)
    print(f'  wrote {stem}.png / .pdf')


def figure_1(df, outdir):
    a = df[df.is_aut]
    fig, ax = plt.subplots(2, 2, figsize=(13, 9))
    x = np.arange(len(df))
    cols = [BLUE if t else GREY for t in df.is_aut]

    # A - accuracy by chromosome, as dots on an untruncated axis
    ax[0,0].scatter(x, df['Pearson r'], c=cols, s=55, edgecolor='#2A2A2A', zorder=3)
    ax[0,0].axhline(a['Pearson r'].mean(), color=RED, ls='--', lw=1.3,
                    label=f"mean autosomal r = {a['Pearson r'].mean():.4f}")
    ax[0,0].set_xticks(x); ax[0,0].set_xticklabels([c[3:] for c in df.Chrom], fontsize=8)
    # dots, not bars, so a focused y-range carries no false zero baseline
    ax[0,0].set_ylim(0.75, 0.95); ax[0,0].set_ylabel('Pearson r'); ax[0,0].set_xlabel('chromosome')
    ax[0,0].set_title(f"A  Prediction accuracy by chromosome\n"
                      f"autosomal range {a['Pearson r'].min():.3f}-{a['Pearson r'].max():.3f}",
                      loc='left', fontweight='bold', fontsize=11)
    ax[0,0].legend(fontsize=8, frameon=False, loc='lower right')

    # B - rank vs linear agreement
    ax[0,1].scatter(df['Pearson r'], df['Spearman ρ'], c=cols, s=55,
                    edgecolor='#2A2A2A', zorder=3)
    lo = min(df['Pearson r'].min(), df['Spearman ρ'].min()) - 0.02
    ax[0,1].plot([lo, 0.93], [lo, 0.93], ':', color='#777', lw=1)
    for _, r in df.iterrows():
        if r.Chrom in ('chr19', 'chr17', 'chr13', 'chrX', 'chrY'):
            ax[0,1].annotate(r.Chrom[3:], (r['Pearson r'], r['Spearman ρ']),
                             xytext=(5, -2), textcoords='offset points', fontsize=8)
    ax[0,1].set_xlabel('Pearson r'); ax[0,1].set_ylabel('Spearman ρ')
    ax[0,1].set_title('B  Rank vs linear agreement', loc='left', fontweight='bold', fontsize=11)

    # C - mean absolute error
    ax[1,0].bar(x, df['MAE'], color=cols, edgecolor='#2A2A2A', linewidth=0.5)
    ax[1,0].axhline(a['MAE'].mean(), color=RED, ls='--', lw=1.3,
                    label=f"autosomal mean = {a['MAE'].mean():.4f}")
    ax[1,0].set_xticks(x); ax[1,0].set_xticklabels([c[3:] for c in df.Chrom], fontsize=8)
    ax[1,0].set_ylabel('mean absolute error'); ax[1,0].set_xlabel('chromosome')
    ax[1,0].set_title('C  Prediction error (MAE)', loc='left', fontweight='bold', fontsize=11)
    ax[1,0].legend(fontsize=8, frameon=False)

    # D - accuracy against chromosome length
    r = np.corrcoef(a.length_mb, a['Pearson r'])[0, 1]
    ax[1,1].scatter(a.length_mb, a['Pearson r'], c=BLUE, s=55, edgecolor='#2A2A2A', zorder=3)
    z = np.polyfit(a.length_mb, a['Pearson r'], 1)
    xs = np.linspace(a.length_mb.min(), a.length_mb.max(), 50)
    ax[1,1].plot(xs, np.polyval(z, xs), '--', color=RED, lw=1.3,
                 label=f'autosomes: r = {r:+.2f}')
    for _, q in a.iterrows():
        if q.Chrom in ('chr1', 'chr19', 'chr21', 'chr13'):
            ax[1,1].annotate(q.Chrom[3:], (q.length_mb, q['Pearson r']),
                             xytext=(5, 2), textcoords='offset points', fontsize=8)
    ax[1,1].set_xlabel('chromosome length (Mb, hg19)'); ax[1,1].set_ylabel('Pearson r')
    ax[1,1].set_title('D  Accuracy shows limited dependence on chromosome size',
                      loc='left', fontweight='bold', fontsize=11)
    ax[1,1].legend(fontsize=8, frameon=False)

    fig.suptitle('Figure 1  |  Genome-wide DNA methylation prediction accuracy',
                 fontsize=14, fontweight='bold')
    fig.text(0.5, -0.01, 'Grey: chrX and chrY, excluded from the autosomal mean. Values are '
             'held-out performance within the training dataset, not independent generalisation. '
             'MSE by chromosome is in Supplementary Figure S6.',
             ha='center', fontsize=9, color='#555')
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    save(fig, 'Figure_01_Genome_prediction_accuracy', outdir)


def figure_2(df, outdir):
    a = df[df.is_aut]
    fig, ax = plt.subplots(2, 2, figsize=(13, 9))
    x = np.arange(len(df))
    acro = {'chr13', 'chr14', 'chr15', 'chr22', 'chrY'}

    # A - DMB-significant windows by arm
    ax[0,0].bar(x, df['DMB-p sig'], color=BLUE, edgecolor='#2A2A2A', linewidth=0.5, label='p arm')
    ax[0,0].bar(x, df['DMB-q sig'], bottom=df['DMB-p sig'], color=PURPLE,
                edgecolor='#2A2A2A', linewidth=0.5, label='q arm')
    for i, c in enumerate(df.Chrom):
        if c in acro:
            ax[0,0].annotate('*', (i, df['dmb_total'].iloc[i] + 120), ha='center',
                             color=RED, fontsize=12)
    ax[0,0].set_xticks(x); ax[0,0].set_xticklabels([c[3:] for c in df.Chrom], fontsize=8)
    ax[0,0].set_ylabel('DMB-significant windows'); ax[0,0].set_xlabel('chromosome')
    ax[0,0].set_title('A  Differentially methylated blocks by chromosome arm',
                      loc='left', fontweight='bold', fontsize=11)
    ax[0,0].legend(fontsize=8, frameon=False)

    # B - density per Mb
    cols = [BLUE if t else GREY for t in df.is_aut]
    ax[0,1].bar(x, df.dmb_per_mb, color=cols, edgecolor='#2A2A2A', linewidth=0.5)
    ax[0,1].axhline(a.dmb_per_mb.mean(), color=RED, ls='--', lw=1.3,
                    label=f'autosomal mean = {a.dmb_per_mb.mean():.1f} / Mb')
    ax[0,1].set_xticks(x); ax[0,1].set_xticklabels([c[3:] for c in df.Chrom], fontsize=8)
    ax[0,1].set_ylabel('DMB windows per Mb'); ax[0,1].set_xlabel('chromosome')
    ax[0,1].set_title('B  DMB density normalised for chromosome length',
                      loc='left', fontweight='bold', fontsize=11)
    ax[0,1].legend(fontsize=8, frameon=False)

    # C - chromatin-territory density
    ax[1,0].bar(x, df.ct_per_mb, color=ORANGE, edgecolor='#2A2A2A', linewidth=0.5)
    ax[1,0].axhline(a.ct_per_mb.mean(), color=RED, ls='--', lw=1.3,
                    label=f'autosomal mean = {a.ct_per_mb.mean():.1f} / Mb')
    ax[1,0].set_xticks(x); ax[1,0].set_xticklabels([c[3:] for c in df.Chrom], fontsize=8)
    ax[1,0].set_ylabel('CT-significant windows per Mb (z > 2.33)')
    ax[1,0].set_xlabel('chromosome')
    ax[1,0].set_title('C  Chromatin-territory instability density',
                      loc='left', fontweight='bold', fontsize=11)
    ax[1,0].text(0.02, 0.95, 'derived from the same methylation data as panels A-B;\n'
                 'not an independent line of evidence', transform=ax[1,0].transAxes,
                 fontsize=8, va='top', style='italic', color='#555')
    ax[1,0].legend(fontsize=8, frameon=False, loc='upper right')

    # D - density against accuracy, descriptive only
    r = np.corrcoef(a.dmb_per_mb, a['Pearson r'])[0, 1]
    ax[1,1].scatter(a.dmb_per_mb, a['Pearson r'], c=BLUE, s=55, edgecolor='#2A2A2A', zorder=3)
    z = np.polyfit(a.dmb_per_mb, a['Pearson r'], 1)
    xs = np.linspace(a.dmb_per_mb.min(), a.dmb_per_mb.max(), 50)
    ax[1,1].plot(xs, np.polyval(z, xs), '--', color=RED, lw=1.3,
                 label=f'autosomes: r = {r:+.2f}')
    for _, q in a.iterrows():
        if q.Chrom in ('chr19', 'chr17', 'chr1', 'chr13'):
            ax[1,1].annotate(q.Chrom[3:], (q.dmb_per_mb, q['Pearson r']),
                             xytext=(5, 2), textcoords='offset points', fontsize=8)
    ax[1,1].set_xlabel('DMB windows per Mb'); ax[1,1].set_ylabel('Pearson r')
    ax[1,1].set_title('D  DMB density vs model performance (descriptive)',
                      loc='left', fontweight='bold', fontsize=11)
    ax[1,1].legend(fontsize=8, frameon=False)

    fig.suptitle('Figure 2  |  Genome-wide landscape of differential methylation '
                 'between H1 and IMR90', fontsize=14, fontweight='bold')
    fig.text(0.5, -0.02, '* acrocentric chromosomes (13, 14, 15, 22) and chrY have negligible '
             'p arms, so their p-arm counts are zero by construction. Grey: chrX, chrY.\n'
             'Panel D is descriptive only: both axes derive from the same framework, so it '
             'cannot serve as biological validation. That rests on Figure 4.',
             ha='center', fontsize=9, color='#555')
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    save(fig, 'Figure_02_Instability_landscape', outdir)


def figure_s6(df, outdir):
    a = df[df.is_aut]
    fig, ax = plt.subplots(figsize=(11, 5))
    x = np.arange(len(df))
    cols = [BLUE if t else GREY for t in df.is_aut]
    ax.bar(x, df['MSE'], color=cols, edgecolor='#2A2A2A', linewidth=0.5)
    ax.axhline(a['MSE'].mean(), color=RED, ls='--', lw=1.3,
               label=f"autosomal mean = {a['MSE'].mean():.4f}")
    ax.set_xticks(x); ax.set_xticklabels([c[3:] for c in df.Chrom], fontsize=9)
    ax.set_xlabel('chromosome'); ax.set_ylabel('mean squared error')
    ax.set_title('Supplementary Figure S6  |  Prediction error by chromosome (MSE)',
                 fontweight='bold', fontsize=13)
    ax.legend(fontsize=9, frameon=False)
    fig.text(0.5, -0.04, 'Companion to Figure 1C, which shows mean absolute error. MSE is '
             'reported separately because it weights outliers heavily. Grey: chrX, chrY.',
             ha='center', fontsize=9, color='#555')
    plt.tight_layout()
    save(fig, 'Fig_S6_MSE_by_chromosome', outdir)


def figure_5b(outdir):
    df = pd.read_csv(os.path.join(TABLES, 'Table_06_GSE186599_3D_validation.csv'),
                     thousands=',')
    df['pct'] = df['% overlap'].str.rstrip('%').astype(float)
    sig = df['Sig.'].str.strip().str.lower() == 'yes'

    def plabel(p):
        p = str(p).strip()
        if p.startswith('<'):
            return 'p ' + p.replace('<', '< ')
        v = float(p)
        return 'p < 0.0001' if v < 1e-4 else f'p = {v:.4f}'

    df['plab'] = df['p-value'].map(plabel)
    order = df.sort_values('pct').index
    d = df.loc[order]

    fig, ax = plt.subplots(figsize=(11, 6))
    cols = ['#4E8A5B' if s else GREY for s in sig.loc[order]]
    y = np.arange(len(d))
    ax.barh(y, d.pct, color=cols, edgecolor='#2A2A2A', linewidth=0.5)
    ax.set_yticks(y); ax.set_yticklabels(d['Comparison'], fontsize=9)
    for i, (p, lab) in enumerate(zip(d.pct, d.plab)):
        ax.annotate(f'{p:.1f}%  ({lab})', (p, i), xytext=(5, 0),
                    textcoords='offset points', va='center', fontsize=8.5)
    ax.set_xlabel('% of query features overlapping the Hi-C reference')
    ax.set_xlim(0, max(d.pct) * 1.45)
    ax.set_title(f'Figure 5b  |  Structural overlap against GSE186599 '
                 f'({int(sig.sum())} of {len(df)} comparisons significant)',
                 fontweight='bold', fontsize=12, loc='left')
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(facecolor='#4E8A5B', edgecolor='#2A2A2A', label='p < 0.05'),
                       Patch(facecolor=GREY, edgecolor='#2A2A2A', label='not significant')],
              fontsize=9, frameon=False, loc='lower right')
    fig.text(0.5, -0.03, "Fisher's exact test, one-sided, against an assumed background rate. "
             'The two lncRNA-vs-TAD-boundary rows are distinguished by boundary call set.',
             ha='center', fontsize=9, color='#555')
    plt.tight_layout()
    save(fig, 'Figure_05b_Structural_overlap_11_comparisons', outdir)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--outdir', default=os.path.join(HERE, '..', 'figures'))
    args = ap.parse_args()
    os.makedirs(args.outdir, exist_ok=True)
    t1 = load_table1()
    print('Regenerating figures from tables/ ...')
    figure_1(t1, args.outdir)
    figure_2(t1, args.outdir)
    figure_s6(t1, args.outdir)
    figure_5b(args.outdir)
    print('\nDone. Figures 3, 5a, 5c, 6, 7 and S1-S5 have no source notebook in this '
          'repository; see docs/RERUN.md.')
