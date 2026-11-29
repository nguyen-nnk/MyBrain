from pathlib import Path
import argparse,csv,subprocess,random,statistics,platform
ROOT=Path(__file__).resolve().parents[1]
ALG=['selection','insertion','heap','quick','merge']
p=argparse.ArgumentParser();p.add_argument('--timeout',type=float,default=300);p.add_argument('--repeats',type=int,default=5);p.add_argument('--slow-repeats',type=int,default=1);args=p.parse_args()
if args.timeout<=0 or min(args.repeats,args.slow_repeats)<1:p.error('positive values required')
rows=list(csv.DictReader((ROOT/'testcases/manifest.csv').open()));out=ROOT/'results';out.mkdir(exist_ok=True)
summary=[]
with (out/'raw_results.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['kind','n','algorithm','run','status','seconds','wall_timeout_s'])
    for row in rows:
        kind,n=row['kind'],int(row['n']);order=ALG.copy();random.Random(2026+n).shuffle(order)
        for alg in order:
            reps=args.slow_repeats if alg in ['selection','insertion'] and n>=100000 else args.repeats
            vals=[];status='OK'
            for run in range(1,reps+1):
                try:
                    cp=subprocess.run([str(ROOT/'benchmark'),alg,str(ROOT/'testcases'/row['file'])],capture_output=True,text=True,timeout=args.timeout)
                    if cp.returncode: status='ERROR';v='';print(cp.stderr,flush=True)
                    else: v=float(cp.stdout);vals.append(v)
                except subprocess.TimeoutExpired:status='TIMEOUT';v=''
                w.writerow([kind,n,alg,run,status,v,args.timeout]);f.flush()
                if status!='OK':break
            summary.append([kind,n,alg,status,statistics.median(vals) if status=='OK' else '',len(vals),reps,args.timeout])
            print(kind,n,alg,status,summary[-1][4],flush=True)
            with (out/'summary.csv').open('w',newline='') as s:
                sw=csv.writer(s);sw.writerow(['kind','n','algorithm','status','median_seconds','completed','planned','wall_timeout_s']);sw.writerows(summary)
cpu=platform.processor()
if Path('/proc/cpuinfo').exists():
    cpu=next((line.split(':',1)[1].strip() for line in Path('/proc/cpuinfo').read_text().splitlines() if line.startswith('model name')),cpu)
(out/'environment.txt').write_text(f'CPU: {cpu}\n{platform.platform()}\n{platform.machine()}\n'+subprocess.check_output(['c++','--version'],text=True)+'\nFlags: -std=c++17 -O2 -Wall -Wextra -Wpedantic (default Makefile)\nTimeout covers process wall time, not only sorting.\n')
