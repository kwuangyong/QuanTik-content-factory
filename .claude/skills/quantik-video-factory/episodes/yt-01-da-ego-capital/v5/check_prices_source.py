"""Python 3.10+; only standard library required. Rebuild adjusted price table from dated snapshots."""
import tarfile, csv, json, struct, math, hashlib, urllib.request, datetime
from pathlib import Path
BASE = Path(__file__).resolve().parent
RAW = BASE/'raw'
RAW.mkdir(exist_ok=True)
FILES = {
    'akane.tar.gz':'https://github.com/akane-cooo/us-stock-data/releases/download/2026-12-18/us_stock-2026-12-18.tar.gz',
    'spy.csv':'https://raw.githubusercontent.com/awakzdev/finance-data/2fcd16f2dd6c9cc4ab7d25dfb4a94e2b4d7f8a9c/spy_stock_data.csv',
    'spycheck.json':'https://raw.githubusercontent.com/00xJS/project-401k/ce0d0d5b0557d0835f240c94bcfe671cd9c01658/data/spy-prices.json',
}
for key, url in FILES.items():
    if not (RAW/key).exists():
        urllib.request.urlretrieve(url, RAW/key)
assert hashlib.sha256((RAW/'akane.tar.gz').read_bytes()).hexdigest()=='fe637d3b2eb7fbb8c6aa564abb053a579a238ee84fee4ad628261c48b01f00d5'
rows=[]
with tarfile.open(RAW/'akane.tar.gz',mode='r:gz') as f:
    data={m.name:f.extractfile(m).read() for m in f if m.isfile() and '/._' not in m.name and m.name.endswith(('day.txt','all.txt','open.day.bin','close.day.bin','factor.day.bin'))}
dates=data['us_stock/calendars/day.txt'].decode().splitlines()
assert dates[-1]=='2026-12-18' and dates==sorted(set(dates))
for line in data['us_stock/instruments/all.txt'].decode().splitlines():
    sym,start,end=line.split()
    fields=[]
    for key in ('open','close','factor'):
        b=data['us_stock/features/'+sym.lower()+'/'+key+'.day.bin']
        v=struct.unpack('<%df'%(len(b)//4),b)
        fields.append((int(v[0]),v[1:]))
    for i,d in enumerate(dates):
        if d<'2025-01-01': continue
        values=[series[i-offset] for offset,series in fields if 0<=i-offset<len(series)]
        if len(values)!=3 or not all(math.isfinite(x) and x>0 for x in values): continue
        rows.append((d,sym.upper(),*values))
check=json.loads((RAW/'spycheck.json').read_text())
raw_spy={datetime.datetime.fromtimestamp(i['ts'],datetime.timezone.utc).date().isoformat():i['price'] for i in check['prices']}
with open(RAW/'spy.csv',newline='') as fi:
    for row in csv.DictReader(fi):
        d=datetime.datetime.strptime(row['Date'],'%d/%m/%Y').date().isoformat()
        if d<'2025-01-01':continue
        op,cl=float(row['Open']),float(row['Adj Close'])
        assert cl==float(row['Close']) and op>0 and cl>0
        rows.append((d,'SPY',op,cl,cl/raw_spy[d]))
rows.sort()
assert len(set(row[:2] for row in rows))==len(rows)
with open(BASE/'prices.csv','w',newline='') as fo:
    writer=csv.writer(fo)
    writer.writerow(['date','symbol','open','close','factor'])
    writer.writerows(rows)
print(len(rows),len(set(i[1] for i in rows)))
daily=[r for r in rows if r[1]=='SPY' and r[0]>='2026-09-21']
print(len(daily),daily[:1],daily[-1:],daily[-1][3]/daily[0][2]-1)
print('ratio range until 17 Dec:',min(i[4] for i in daily[:-1]),max(i[4] for i in daily[:-1]))
