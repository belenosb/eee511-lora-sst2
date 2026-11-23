import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
p=Path(__file__).resolve().parent/'figures';p.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':8,'axes.titlesize':9,'axes.labelsize':8,'xtick.labelsize':7.5,'ytick.labelsize':7.5,'pdf.fonttype':42, 'savefig.bbox':'tight'})
models=['Full FT','LoRA r=4','LoRA r=8','LoRA r=16']
acc=[92.20,92.55,92.55,92.78]
params=[124647170,739586,887042,1181954]
# Accuracy vs parameters log-scale
fig,ax=plt.subplots(figsize=(3.35,2.45))
markers=['s','o','^','D']
for i in range(4):
 ax.scatter(params[i]/1e6,acc[i],s=45,marker=markers[i],label=models[i],edgecolor='black',linewidths=.6,zorder=3)
ax.set_xscale('log');ax.set_xlim(.5,220);ax.set_ylim(91.85,93.15)
ax.set_xticks([.7,1,10,100]);ax.set_xticklabels(['0.7','1','10','100']);ax.set_xlabel('Trainable parameters (millions; logarithmic scale)')
ax.set_ylabel('SST-2 validation accuracy (%)')
ax.grid(True,alpha=.2,which='major');ax.legend(fontsize=6.5,loc='lower left',ncol=2,frameon=False)
ax.annotate('92.78%',(params[3]/1e6,acc[3]),(5,6),textcoords='offset points',fontsize=7)
fig.tight_layout(pad=.7);fig.savefig(p/'accuracy_parameters.pdf');plt.close(fig)
# Time and memory 2 panels
fig,axes=plt.subplots(1,2,figsize=(6.85,2.25))
for ax,ys,ylabel,fmt in zip(axes,[[595.2,358.84,359.82,357.54],[3.28,.83,.83,.84]],['Training time (s)','Peak allocated GPU memory (GiB)'],['{:.1f}','{:.2f}']):
 x=np.arange(4);bars=ax.bar(x,ys,width=.64,edgecolor='black',linewidth=.45)
 ax.set_xticks(x,['Full FT','r=4','r=8','r=16']);ax.set_ylabel(ylabel);ax.grid(axis='y',alpha=.18);ax.set_axisbelow(True)
 ax.set_ylim(0,max(ys)*1.22)
 for bar,y in zip(bars,ys):ax.text(bar.get_x()+bar.get_width()/2,y+max(ys)*.027,fmt.format(y),ha='center',va='bottom',fontsize=7)
fig.tight_layout(pad=.8,w_pad=2.0);fig.savefig(p/'resources.pdf');plt.close(fig)
# confusion matrix array
cms=[np.array([[387,41],[24,420]]),np.array([[391,37],[28,416]]),np.array([[385,43],[20,424]])]
fig,axes=plt.subplots(1,3,figsize=(6.85,2.15))
for ax,cm,r in zip(axes,cms,[4,8,16]):
 ax.imshow(cm,cmap='Greys',vmin=0,vmax=500)
 ax.set_xticks([0,1],['Neg.','Pos.']);ax.set_yticks([0,1],['Neg.','Pos.']);ax.set_title(f'r = {r}')
 for i in range(2):
  for j in range(2):ax.text(j,i,str(cm[i,j]),ha='center',va='center',fontsize=8,color=('white' if cm[i,j]>270 else 'black'))
axes[0].set_ylabel('True class');axes[1].set_xlabel('Predicted class')
fig.tight_layout(pad=.8,w_pad=1.5);fig.savefig(p/'confusion_matrices.pdf');plt.close(fig)
# error membership bonus
names=['r4 only','r8 only','r16 only','r4+r8','r4+r16','r8+r16','All 3']
vals=[8,8,5,4,5,5,48]
fig,ax=plt.subplots(figsize=(3.4,2.65))
y=np.arange(len(names));bars=ax.barh(y,vals,edgecolor='black',linewidth=.4)
ax.set_yticks(y,names);ax.invert_yaxis();ax.set_xlim(0,57);ax.set_xlabel('Number of reviews (exclusive error pattern)');ax.grid(axis='x',alpha=.2);ax.set_axisbelow(True)
for i,v in enumerate(vals):ax.text(v+.7,i,str(v),va='center',fontsize=7.5)
fig.tight_layout(pad=.8);fig.savefig(p/'error_membership.pdf');plt.close(fig)
# disagreement heatmap
mat=np.array([[0,26,22],[26,0,22],[22,22,0]])
fig,ax=plt.subplots(figsize=(3.35,2.65))
im=ax.imshow(mat,cmap='Greys',vmin=0,vmax=30)
ax.set_xticks(range(3),['r=4','r=8','r=16']);ax.set_yticks(range(3),['r=4','r=8','r=16']);ax.set_title('Pairwise prediction disagreements')
for i in range(3):
 for j in range(3):ax.text(j,i,str(mat[i,j]),ha='center',va='center',color=('white' if mat[i,j]>20 else 'black'),fontsize=10)
fig.tight_layout(pad=.8);fig.savefig(p/'disagreement.pdf');plt.close(fig)
print('Figures generated:',*[x.name for x in p.glob('*.pdf')])
