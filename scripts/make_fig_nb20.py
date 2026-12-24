"""Fig_NB20_benchmark from the 3-chromosome Table 12 (chr1+chr19+chr21, 900,000 windows)."""
import pandas as pd, numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
d=pd.read_csv('tables/Table_12_benchmark_baselines.csv')
d=d.dropna(subset=['Held-out r']).sort_values('Held-out r',ascending=False).reset_index(drop=True)
mn=d[d.Method.str.contains('MethNet')]['Held-out r'].iloc[0]
fig,ax=plt.subplots(1,2,figsize=(14,5.4))
col=['#8E44AD' if 'MethNet' in m else ('#DD8452' if m.startswith('Ridge, window only') else '#6C8EBF') for m in d.Method]
y=np.arange(len(d))[::-1]
ax[0].barh(y,d['Held-out r'],color=col,alpha=.9,edgecolor='white')
for yi,(v,m) in zip(y,zip(d['Held-out r'],d.Method)):
    ax[0].text(v+.006,yi,f'{v:.4f}',va='center',fontsize=9)
ax[0].set_yticks(y); ax[0].set_yticklabels(d.Method,fontsize=9)
ax[0].set_xlim(0,1.02); ax[0].set_xlabel('held-out Pearson r (IMR90 test set)')
ax[0].set_title('A  MethNet against simpler methods on identical features',fontsize=11,loc='left')
o=d[~d.Method.str.contains('MethNet')].copy(); o['adv']=mn-o['Held-out r']
o=o.sort_values('adv'); y2=np.arange(len(o))[::-1]
ax[1].barh(y2,o.adv,color=['#C44E52' if a<0 else '#6C8EBF' for a in o.adv],alpha=.9,edgecolor='white')
ax[1].axvline(0,color='k',lw=1)
ax[1].axvline(.02,ls='--',color='firebrick',lw=1.2,label='decisive margin (0.02)')
ax[1].axvline(.005,ls=':',color='darkorange',lw=1.2,label='marginal (0.005)')
ax[1].set_yticks(y2); ax[1].set_yticklabels(o.Method,fontsize=9)
ax[1].set_xlabel('MethNet advantage in r'); ax[1].legend(fontsize=8,frameon=False)
ax[1].set_title('B  Advantage over each baseline',fontsize=11,loc='left')
for a in ax: a.spines[['top','right']].set_visible(False)
fig.suptitle('NB20  |  Benchmark on chr1 + chr19 + chr21 (900,000 pooled windows)',
             fontsize=13,fontweight='bold')
plt.tight_layout(rect=[0,0,1,.95])
for e in ('png','pdf'): plt.savefig(f'figures/Fig_NB20_benchmark.{e}',dpi=200,bbox_inches='tight')
print(d[['Method','Held-out r']].to_string(index=False))
print(f'\nMethNet {mn:.4f}; best baseline {o["Held-out r"].max():.4f}; gap {mn-o["Held-out r"].max():+.4f}')
