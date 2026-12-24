"""Table 8 and Figures 6-7 from the gate-passing NB11R v2 per-sample table."""
import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.stats import kruskal, pearsonr

SRC='results/NB11R_rebuild/ESSI_v2_per_sample_WITH_SUBTYPE.csv'
d=pd.read_csv(SRC)
ORDER=['WNT','SHH','Group3','Group4']
COMP=['C1_DNAmAge','C2_Instability','C3_CancerScore']
CLR={'WNT':'#4C72B0','SHH':'#DD8452','Group3':'#55A868','Group4':'#C44E52'}
thr=d.ESSI_v2.quantile(2/3)
d['high']=d.ESSI_v2>=thr

# ---------------- Table 8 ----------------
rows=[]
for k in ORDER:
    s=d[d.Subtype==k]
    rows.append(dict(subgroup=k, n=len(s),
        ESSI_mean=round(s.ESSI_v2.mean(),2), ESSI_sd=round(s.ESSI_v2.std(),2),
        ESSI_median=round(s.ESSI_v2.median(),2),
        pct_high_tertile=round(100*s.high.mean(),1),
        C1_DNAmAge_mean=round(s.C1_DNAmAge.mean(),4),
        C2_Instability_mean=round(s.C2_Instability.mean(),4),
        C3_CancerScore_mean=round(s.C3_CancerScore.mean(),4)))
t8=pd.DataFrame(rows)
h=kruskal(*[d.loc[d.Subtype==k,'ESSI_v2'] for k in ORDER])
t8.loc[len(t8)]=dict(subgroup='ALL', n=len(d), ESSI_mean=round(d.ESSI_v2.mean(),2),
    ESSI_sd=round(d.ESSI_v2.std(),2), ESSI_median=round(d.ESSI_v2.median(),2),
    pct_high_tertile=round(100*d.high.mean(),1),
    C1_DNAmAge_mean=round(d.C1_DNAmAge.mean(),4),
    C2_Instability_mean=round(d.C2_Instability.mean(),4),
    C3_CancerScore_mean=round(d.C3_CancerScore.mean(),4))
t8.to_csv('tables/Table_08_ESSI_by_subgroup.csv',index=False)
print(t8.to_string(index=False))
print(f'\nKruskal-Wallis H = {h.statistic:.3f}, p = {h.pvalue:.3e}; high-tertile cut = {thr:.2f}')

# ---------------- Figure 6 ----------------
fig,ax=plt.subplots(1,3,figsize=(15,4.6))
data=[d.loc[d.Subtype==k,'ESSI_v2'].values for k in ORDER]
bp=ax[0].boxplot(data,tick_labels=ORDER,patch_artist=True,widths=.6,showfliers=False)
for p,k in zip(bp['boxes'],ORDER): p.set_facecolor(CLR[k]); p.set_alpha(.75)
for m in bp['medians']: m.set_color('black')
for i,(k,v) in enumerate(zip(ORDER,data)):
    ax[0].scatter(np.random.normal(i+1,.07,len(v)),v,s=4,color='k',alpha=.18,zorder=3)
ax[0].axhline(thr,ls='--',c='firebrick',lw=1.2,label=f'high-ESSI cut {thr:.1f}')
ax[0].axhline(d.ESSI_v2.median(),ls=':',c='grey',lw=1.2,label=f'median {d.ESSI_v2.median():.1f}')
ax[0].set_ylabel('ESSI (v2, corrected)'); ax[0].legend(fontsize=8,frameon=False)
ax[0].set_title(f'A. ESSI by subgroup\nK-W H = {h.statistic:.1f}, p = {h.pvalue:.1e}',fontsize=10)

ang=np.linspace(0,2*np.pi,len(COMP),endpoint=False).tolist(); ang+=ang[:1]
axr=plt.subplot(1,3,2,polar=True)
for k in ORDER:
    v=[d.loc[d.Subtype==k,c].mean() for c in COMP]; v+=v[:1]
    axr.plot(ang,v,color=CLR[k],lw=1.8,label=k); axr.fill(ang,v,color=CLR[k],alpha=.08)
axr.set_xticks(ang[:-1]); axr.set_xticklabels(['C1\nDNAmAge','C2\nInstability','C3\nCancerScore'],fontsize=8)
axr.set_title('B. Mean component profile',fontsize=10,pad=18)
axr.legend(fontsize=7,frameon=False,loc='upper right',bbox_to_anchor=(1.22,1.1))

bot=np.zeros(len(ORDER)); cc=['#8c96c6','#88419d','#4d004b']
for c,col in zip(COMP,cc):
    v=np.array([d.loc[d.Subtype==k,c].mean() for k in ORDER])
    ax[2].bar(ORDER,v,bottom=bot,color=col,label=c.split('_')[1] if '_' in c else c)
    bot+=v
ax[2].set_ylabel('summed component mean'); ax[2].legend(fontsize=8,frameon=False)
ax[2].set_title('C. Component contributions',fontsize=10)
for a in (ax[0],ax[2]): a.spines[['top','right']].set_visible(False)
ax[1].axis('off')
plt.tight_layout()
for e in ('png','pdf'): plt.savefig(f'figures/Figure_06_ESSI_overview.{e}',dpi=200,bbox_inches='tight')
plt.close()

# ---------------- Figure 7 ----------------
fig,ax=plt.subplots(2,3,figsize=(15,8.6)); ax=ax.ravel()
for i,(c,lab) in enumerate([('DNAmAge_clipped','DNAmAge (clipped)'),
                            ('C2_Instability','Epigenetic instability (C2)'),
                            ('C3_CancerScore','CancerScore (C3)')]):
    r,p=pearsonr(d.ESSI_v2,d[c])
    for k in ORDER:
        s=d[d.Subtype==k]; ax[i].scatter(s[c],s.ESSI_v2,s=7,color=CLR[k],alpha=.55,label=k)
    b=np.polyfit(d[c],d.ESSI_v2,1); xs=np.linspace(d[c].min(),d[c].max(),50)
    ax[i].plot(xs,np.polyval(b,xs),'k-',lw=1.3)
    ax[i].set_xlabel(lab); ax[i].set_ylabel('ESSI (v2)')
    ax[i].set_title(f'{"ABC"[i]}. r = {r:+.3f}, p = {p:.1e}',fontsize=10)
ax[0].legend(fontsize=7,frameon=False)

pct=[100*d.loc[d.Subtype==k,'high'].mean() for k in ORDER]
ax[3].bar(ORDER,pct,color=[CLR[k] for k in ORDER],alpha=.85)
ax[3].axhline(33.3,ls='--',c='grey',lw=1.2,label='33.3% expected')
for i,v in enumerate(pct): ax[3].text(i,v+1.5,f'{v:.0f}%',ha='center',fontsize=9)
ax[3].set_ylabel('% in high-ESSI tertile'); ax[3].set_ylim(0,100)
ax[3].legend(fontsize=8,frameon=False); ax[3].set_title('D. High-ESSI tertile by subgroup',fontsize=10)

cm=d[COMP].corr()
im=ax[4].imshow(cm,cmap='RdBu_r',vmin=-1,vmax=1)
ax[4].set_xticks(range(3)); ax[4].set_xticklabels([c.split('_')[1] for c in COMP],rotation=35,ha='right',fontsize=8)
ax[4].set_yticks(range(3)); ax[4].set_yticklabels([c.split('_')[1] for c in COMP],fontsize=8)
for i in range(3):
    for j in range(3):
        ax[4].text(j,i,f'{cm.iloc[i,j]:.2f}',ha='center',va='center',
                   color='white' if abs(cm.iloc[i,j])>.6 else 'black',fontsize=9)
plt.colorbar(im,ax=ax[4],fraction=.046)
mx=cm.where(~np.eye(3,dtype=bool)).abs().max().max()
ax[4].set_title(f'E. Component correlations\nlargest |r| off-diagonal = {mx:.2f}',fontsize=10)

ax[5].hist(d.ESSI_v2,bins=40,color='#4C72B0',alpha=.8,edgecolor='white')
ax[5].axvline(thr,ls='--',c='firebrick',lw=1.3,label=f'high-ESSI cut {thr:.1f}')
ax[5].axvline(d.ESSI_v2.median(),ls=':',c='grey',lw=1.3,label=f'median {d.ESSI_v2.median():.1f}')
ax[5].set_xlabel('ESSI (v2)'); ax[5].set_ylabel('samples')
ax[5].legend(fontsize=8,frameon=False); ax[5].set_title('F. ESSI distribution (n = 763)',fontsize=10)
for a in ax: a.spines[['top','right']].set_visible(False)
plt.tight_layout()
for e in ('png','pdf'): plt.savefig(f'figures/Figure_07_ESSI_correlations.{e}',dpi=200,bbox_inches='tight')
plt.close()
print('\nfigures written')
