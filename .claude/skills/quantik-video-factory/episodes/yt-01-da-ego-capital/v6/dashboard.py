"""Export a self-contained viewer from the simulation CSV. No online dependencies."""
import json
from replay import ROOT, read, LANES, CAP
def export():
    rows=read('equity.csv');stats=read('rank.csv')
    alt={r['date']:r for r in read('controls.csv')}
    session={r['date']:r for r in read('sessions.csv')}
    de={r['date']:r for r in read('daily.csv') if r['lane']=='DE'}
    items=[]
    for r in rows:
        d=r['date']
        items.append([d,*[float(r[k]) for k in LANES],float(alt[d]['no_cap']),float(de[d]['dd']),float(de[d]['cash']),
            float(alt[d]['equal_full']),float(alt[d]['matched_spy']),session[d]['category'],
            float(session[d]['de_ret']),float(session[d]['spy_ret']),session[d]['driver'],float(session[d]['pnl_before_cost'])])
    html=(ROOT/'viewer.html.in').read_text()
    (ROOT/'DA-EGO.html').write_text(html.replace('/*DATA*/',json.dumps(items)).replace('/*CAP*/',str(CAP)))
if __name__=='__main__':export()
