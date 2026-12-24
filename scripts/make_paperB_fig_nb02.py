import pandas as pd, numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
OUT='/home/claude/paperB/figures'
d=pd.read_csv('results/NB02_architecture/NB02_dmb_architecture_results.csv')
c=d[d.analysis=='1_compartment_B'].copy()
order=[f'chr{i}' for i in list(range(1,23))+['X']]
c['k']=c.chrom.map({v:i for i,v in enumerate(order)}); c=c.sort_values('k')
fig,ax=plt.subplots(1,2,figsize=(15,5.6),gridspec_kw={'width_ratios':[1.5,1]})
x=np.arange(len(order)); w=.38
for i,(ct,col) in enumerate([('H1','#6C8EBF'),('IMR90','#C44E52')]):
    s=c[c.cell_type==ct].set_index('chrom').reindex(order)
    ax[0].bar(x+(i-.5)*w,s.obs_frac_B,w,color=col,alpha=.9,edgecolor='white',label=f'{ct} DMB bins')
    ax[0].scatter(x+(i-.5)*w,s.matched_null_mean,s=16,color='k',zorder=4,
                  label='matched null' if i==0 else None)
ax[0].set_xticks(x); ax[0].set_xticklabels(order,rotation=60,ha='right',fontsize=8)
ax[0].set_ylabel('fraction of DMB bins in compartment B'); ax[0].set_ylim(0,1.02)
ax[0].axhline(.5,ls=':',color='grey',lw=1)
ax[0].legend(fontsize=8,frameon=False,ncol=3); ax[0].set_title('A  DMB occupancy of the B compartment, by chromosome',fontsize=11,loc='left')

s=c[c.cell_type=='IMR90'].set_index('chrom').reindex(order)
h=c[c.cell_type=='H1'].set_index('chrom').reindex(order)
ax[1].scatter(h.matched_null_mean,h.obs_frac_B,s=42,color='#6C8EBF',alpha=.85,label='H1',edgecolor='white',lw=.6)
ax[1].scatter(s.matched_null_mean,s.obs_frac_B,s=42,color='#C44E52',alpha=.85,label='IMR90',edgecolor='white',lw=.6)
lim=[0,1]; ax[1].plot(lim,lim,'k--',lw=1.2,label='no enrichment')
ax[1].set_xlim(.3,.9); ax[1].set_ylim(0,1.02)
ax[1].set_xlabel('matched-background B fraction'); ax[1].set_ylabel('observed B fraction')
ax[1].legend(fontsize=8,frameon=False)
nsig=(c[c.cell_type=='IMR90'].q_matched<0.05).sum()
ax[1].set_title(f'B  Observed against matched null\nIMR90: {nsig} of {len(s)} chromosomes at q < 0.05',fontsize=11,loc='left')
for a in ax: a.spines[['top','right']].set_visible(False)
fig.suptitle('DMBs are enriched in the B compartment, more strongly in IMR90 than H1',fontsize=13,fontweight='bold')
plt.tight_layout(rect=[0,0,1,.93])
for e in ('png','pdf'): plt.savefig(f'{OUT}/Figure_05_DMB_compartment.{e}',dpi=200,bbox_inches='tight')
print('IMR90 mean obs B frac %.3f vs matched null %.3f'%(s.obs_frac_B.mean(),s.matched_null_mean.mean()))
print('H1    mean obs B frac %.3f vs matched null %.3f'%(h.obs_frac_B.mean(),h.matched_null_mean.mean()))
print('IMR90 chromosomes q_matched<0.05:',nsig,'of',len(s))
