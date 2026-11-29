from pathlib import Path
import csv, math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]; out=ROOT/'results/figures';out.mkdir(exist_ok=True)
rows=list(csv.DictReader((ROOT/'results/summary.csv').open()))
algs=['selection','insertion','heap','quick','merge']
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.dpi':150})
for name,group in [('scalability',algs),('efficient',algs[2:])]:
    fig,ax=plt.subplots(figsize=(7.6,4.2))
    for alg in group:
        rr=sorted([r for r in rows if r['kind']=='random' and r['algorithm']==alg],key=lambda r:int(r['n']))
        ax.plot([int(r['n']) for r in rr],[float(r['median_seconds']) if r['status']=='OK' else math.nan for r in rr],'.-',label=alg.title())
        tt=[r for r in rr if r['status']=='TIMEOUT'];ax.scatter([int(r['n']) for r in tt],[float(r['wall_timeout_s']) for r in tt],marker='x',s=25,color=ax.lines[-1].get_color())
    ax.set(xscale='log',yscale='log',xlabel='Array size (n)',ylabel='Sorting time (s)');ax.grid(True,which='major',alpha=.25);ax.legend(ncol=2);fig.tight_layout();fig.savefig(out/f'{name}.pdf');fig.savefig(out/f'{name}.png');plt.close(fig)
for n in [1000,10000,100000]:
    kinds=['random','sorted','reverse','nearly','duplicates','equal'];fig,ax=plt.subplots(figsize=(8,4.3));lookup={(r['kind'],r['algorithm']):r for r in rows if int(r['n'])==n}
    for i,alg in enumerate(algs):
        for j,k in enumerate(kinds):
            r=lookup.get((k,alg));x=j+(i-2)*.15
            if r and r['status']=='OK':ax.bar(x,float(r['median_seconds']),width=.14,color=f'C{i}',label=alg.title() if j==0 else None)
            elif r and r['status']=='TIMEOUT':ax.scatter(x,float(r['wall_timeout_s']),marker='x',color=f'C{i}')
    ax.set(yscale='log',ylabel='Sorting time (s)',xticks=range(len(kinds)),xticklabels=kinds);ax.grid(axis='y',alpha=.2);ax.legend(ncol=3);fig.tight_layout();fig.savefig(out/f'sensitivity_{n}.pdf');fig.savefig(out/f'sensitivity_{n}.png');plt.close(fig)
