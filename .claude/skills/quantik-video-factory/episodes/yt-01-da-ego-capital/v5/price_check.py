"""Run check_prices_source.py first. Other mirrors can share Yahoo as upstream."""
from pathlib import Path
import csv
P=Path(__file__).resolve().parent
with (P/'bars.csv').open() as f:
    a={(i['date'],i['symbol']):i for i in csv.DictReader(f) if i['date']>='2026-09-11'}
out=[]
with (P/'prices.csv').open() as f:
    for i in csv.DictReader(f):
        k=i['date'],i['symbol']
        if k in a:
            diff=[abs(float(i[j])/float(i['factor'])-float(a[k][j])) for j in ['open','close']]
            out.append([*k,*diff])
assert len(out)==70*12 and set(a)-{tuple(t[:2]) for t in out}=={(d,'UTHR') for d,_ in a}
with (P/'mirror-check.csv').open('w') as f:
    w=csv.writer(f);w.writerow(['date','symbol','delta_open','delta_close']);w.writerows(out)
print(len(out),max(t[2] for t in out),max(t[3] for t in out),[t for t in out if max(t[2:])>.01][:5])
