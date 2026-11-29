from pathlib import Path
import csv
ROOT=Path(__file__).resolve().parents[1];out=ROOT/'report';rows=list(csv.DictReader((ROOT/'results/summary.csv').open()))
lookup={(r['kind'],int(r['n']),r['algorithm']):r for r in rows};algs=['selection','insertion','heap','quick','merge'];sizes=sorted({int(r['n']) for r in rows if r['kind']=='random'})
def fmt(k,n,a):
    r=lookup.get((k,n,a));return ('--' if not r else f"{float(r['median_seconds']):.6f}" if r['status']=='OK' else 'TO' if r['status']=='TIMEOUT' else 'ERR')
def table(k,ns):return '\n'.join(' & '.join([f'{n:,}']+[fmt(k,n,a) for a in algs])+r' \\' for n in ns)
(out/'table_random.tex').write_text(table('random',sizes)+'\n'+r'\bottomrule'+'\n')
(out/'table_sensitivity.tex').write_text('\n'.join(' & '.join([k,f'{n:,}']+[fmt(k,n,a) for a in algs])+r' \\' for n in [1000,10000,100000] for k in ['random','sorted','reverse','nearly','duplicates','equal'])+'\n'+r'\bottomrule'+'\n')
oks=sum(r['status']=='OK' for r in rows);tos=sum(r['status']=='TIMEOUT' for r in rows);errs=sum(r['status']=='ERROR' for r in rows)
lines=[f'Có {len(rows)} tổ hợp thuật toán--dữ liệu, trong đó {oks} hoàn thành và được xác minh đúng, {tos} timeout, {errs} lỗi.']
for n in [1000,10000,100000,1000000]:
    rr=[lookup['random',n,a] for a in algs if ('random',n,a) in lookup and lookup['random',n,a]['status']=='OK']
    if rr:
        best=min(rr,key=lambda r:float(r['median_seconds']));lines.append(f'Với mảng random {n:,} phần tử, thuật toán nhanh nhất trong các lần hoàn thành là {best["algorithm"].title()} Sort ({float(best["median_seconds"]):.6f} s).')
for n in [10000,100000]:
    a=lookup.get(('random',n,'insertion'));b=lookup.get(('sorted',n,'insertion'))
    if a and b and a['status']==b['status']=='OK':lines.append(f'Insertion Sort ở n = {n:,}: random chậm hơn sorted khoảng {float(a["median_seconds"])/max(float(b["median_seconds"]),1e-12):.1f} lần; phù hợp với phân tích số nghịch thế.')
(out/'findings.tex').write_text('\n\n'.join(lines))
(out/'runconfig.tex').write_text(f'Giới hạn wall-clock mỗi process trong bộ kết quả này: {rows[0]["wall_timeout_s"]} giây. Các tổ hợp thông thường chạy {max(int(r["planned"]) for r in rows)} lần; Selection/Insertion từ 100.000 phần tử chạy {min(int(r["planned"]) for r in rows)} lần. Nếu timeout hoặc lỗi thì dừng tổ hợp và không tính median từ các lần chưa đầy đủ.')
# Environment is regenerated from the actual run; escape TeX special characters.
import re
env=(ROOT/'results/environment.txt').read_text().splitlines()
def esc(s):return re.sub(r'([_#%&{}$])',r'\\\1',s)
(out/'environment.tex').write_text('\\begin{quote}\\small\n'+r'\\ '.join(esc(s) for s in env if s.strip())+'\n\\end{quote}')
