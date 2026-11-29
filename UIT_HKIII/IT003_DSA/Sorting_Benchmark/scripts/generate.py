from pathlib import Path
import random, hashlib, csv
ROOT=Path(__file__).resolve().parents[1]
SIZES=[100,1000,10000,20000,30000,40000,50000,60000,70000,80000,100000,150000,200000,250000,300000,500000,600000,700000,800000,900000,1000000]
def generate(kind,n):
    r=random.Random(42+n)
    a=[r.randint(-10**9,10**9) for _ in range(n)]
    if kind=='sorted': a.sort()
    elif kind=='reverse': a.sort(reverse=True)
    elif kind=='nearly':
        a.sort()
        for _ in range(max(1,n//100)):
            i=r.randrange(n-1);a[i],a[i+1]=a[i+1],a[i]
    elif kind=='duplicates': a=[r.randrange(16) for _ in range(n)]
    elif kind=='equal': a=[7]*n
    return a
if __name__=='__main__':
    out=ROOT/'testcases';out.mkdir(exist_ok=True)
    with (out/'manifest.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['kind','n','file','seed','sha256'])
        for kind,ns in [('random',SIZES)]+[(k,[1000,10000,100000]) for k in ['sorted','reverse','nearly','duplicates','equal']]:
            for n in ns:
                p=out/f'{kind}_{n}.txt';a=generate(kind,n)
                p.write_text(str(n)+'\n'+' '.join(map(str,a))+'\n')
                w.writerow([kind,n,p.name,42+n,hashlib.sha256(p.read_bytes()).hexdigest()])
