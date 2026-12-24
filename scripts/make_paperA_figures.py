import pandas as pd, numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
OUT='/home/claude/paperA/figures'
CH=['chr1','chr19','chr21']; CC={'chr1':'#4C72B0','chr19':'#DD8452','chr21':'#55A868'}

# ---- Figure 2: architecture ablation ----
a=pd.read_csv('tables/Table_10_architecture_ablation.csv')
full=a[a.Arm=='full'].iloc[0]
a=a.sort_values('mean_r',ascending=False).reset_index(drop=True)
fig,ax=plt.subplots(1,2,figsize=(15,6),gridspec_kw={'width_ratios':[1.25,1]})
y=np.arange(len(a))[::-1]
for c in CH:
    ax[0].scatter(a['r_'+c],y,s=52,color=CC[c],label=c,zorder=3,edgecolor='white',lw=.6)
ax[0].scatter(a.mean_r,y,marker='|',s=320,color='k',lw=1.8,label='mean',zorder=4)
ax[0].axvline(full.mean_r,ls='--',color='firebrick',lw=1.3,label=f'full model ({full.mean_r:.4f})')
ax[0].set_yticks(y); ax[0].set_yticklabels(a.Arm,fontsize=9)
ax[0].set_xlabel('held-out Pearson r'); ax[0].legend(fontsize=8,frameon=False,loc='center left',bbox_to_anchor=(0.02,0.42))
ax[0].set_title('A  Twelve ablation arms, three chromosomes',fontsize=11,loc='left')

arch=a[a.Arm.isin(['full','no architecture branch','compartment only','insulation + boundary only',
                   'contact-weighted methylation only','compartment + insulation only','no positional encoding'])].copy()
arch['d']=arch.mean_r-full.mean_r; arch=arch.sort_values('d')
y2=np.arange(len(arch))[::-1]
ax[1].barh(y2,arch.d,color=['#55A868' if v>0 else '#C44E52' for v in arch.d],alpha=.9,edgecolor='white')
ax[1].axvline(0,color='k',lw=1.1)
ax[1].set_yticks(y2); ax[1].set_yticklabels(arch.Arm,fontsize=9)
ax[1].set_xlabel('mean r minus full model')
ax[1].set_title('B  Every architecture arm sits within 0.001 r of the full model',fontsize=11,loc='left')
for a_ in ax: a_.spines[['top','right']].set_visible(False)
fig.suptitle('Figure 2  |  Architecture ablation (chr1, chr19, chr21)',fontsize=13,fontweight='bold')
plt.tight_layout(rect=[0,0,1,.95])
for e in ('png','pdf'): plt.savefig(f'{OUT}/Figure_02_architecture_ablation.{e}',dpi=200,bbox_inches='tight')
plt.close()

# ---- Figure 3: split schemes ----
s=pd.read_csv('tables/Supplementary_Table_S7_split_schemes.csv')
per=s[s.chrom!='mean']; mean=s[s.chrom=='mean'].iloc[0]
fig,ax=plt.subplots(1,2,figsize=(14,5.4))
x=np.arange(len(per)); w=.26
for i,(k,lab,col) in enumerate([('random_r','random split','#6C8EBF'),('block_r','5 Mb block split','#DD8452'),('loco_r','leave-one-chromosome-out','#55A868')]):
    sd=per['random_sd'] if k=='random_r' else (per['block_sd'] if k=='block_r' else None)
    ax[0].bar(x+(i-1)*w,per[k],w,yerr=sd,capsize=3,label=lab,color=col,alpha=.9,edgecolor='white')
ax[0].set_xticks(x); ax[0].set_xticklabels(per.chrom); ax[0].set_ylim(.75,.96)
ax[0].set_ylabel('held-out Pearson r'); ax[0].legend(fontsize=8,frameon=False)
ax[0].set_title('A  Three split schemes by chromosome',fontsize=11,loc='left')

ax[1].bar(per.chrom,per.loco_minus_random,color='#55A868',alpha=.9,edgecolor='white',label='LOCO - random')
ax[1].bar(per.chrom,-per.random_minus_block,color='#DD8452',alpha=.9,edgecolor='white',label='block - random')
ax[1].axhline(0,color='k',lw=1.1)
for i,(a_,b_) in enumerate(zip(per.loco_minus_random,per.random_minus_block)):
    ax[1].text(i,a_+.002,f'+{a_:.4f}',ha='center',fontsize=8)
    ax[1].text(i,-b_-.006,f'-{b_:.4f}',ha='center',fontsize=8)
ax[1].set_ylabel('difference in r from the random split'); ax[1].legend(fontsize=8,frameon=False)
ax[1].set_title('B  LOCO is positive on every chromosome',fontsize=11,loc='left')
for a_ in ax: a_.spines[['top','right']].set_visible(False)
fig.suptitle('Figure 3  |  Spatial leakage controls',fontsize=13,fontweight='bold')
plt.tight_layout(rect=[0,0,1,.94])
for e in ('png','pdf'): plt.savefig(f'{OUT}/Figure_03_split_schemes.{e}',dpi=200,bbox_inches='tight')
plt.close()

# ---- Supplementary Figure S2: autocorrelation ----
ac=pd.read_csv('tables/Supplementary_Table_S6_autocorrelation.csv')
fig,ax=plt.subplots(figsize=(7.2,4.6))
ax.semilogx(ac.lag_bp,ac.pearson_r,'o-',color='#4C72B0',lw=1.8,ms=6)
ax.axhline(ac.pearson_r.iloc[0]/2,ls='--',color='firebrick',lw=1.2,
           label=f'half of r at 100 bp ({ac.pearson_r.iloc[0]/2:.3f})')
ax.axvline(1000,ls=':',color='grey',lw=1.4,label='half-decay ~1 kb')
ax.axvline(5_000_000,ls='-.',color='#55A868',lw=1.4,label='5 Mb block size')
ax.set_xlabel('lag (bp)'); ax.set_ylabel('methylation autocorrelation (Pearson r)')
ax.legend(fontsize=8,frameon=False); ax.spines[['top','right']].set_visible(False)
ax.set_title('Supplementary Figure S2  |  Methylation autocorrelation decay',fontsize=11)
plt.tight_layout()
for e in ('png','pdf'): plt.savefig(f'{OUT}/Supplementary_Figure_S2_autocorrelation.{e}',dpi=200,bbox_inches='tight')
print('figures written')
print(f"full {full.mean_r:.5f} | no-arch {a[a.Arm=='no architecture branch'].mean_r.iloc[0]:.5f}")
