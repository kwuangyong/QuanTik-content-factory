"""Python 3. Dữ liệu mô phỏng, một tài sản, ngày tăng dần, giá theo điểm."""
from pathlib import Path
import csv
opens = [100,102,100,103,105,103,101,104]
closes = [102,101,103,104,103,102,103,101]
fee = 0.1  # điểm cho cả lượt, gồm chi phí và trượt giá giả định

def audit(o, c):
    assert len(o)==len(c)>0
    moves = [y-x for x,y in zip(o,c)]
    green = [int(d>0) for d in moves]
    old = green
    new = [0]+green[:-1]
    def pnl(flags):
        return [flag*d for flag,d in zip(flags,moves)]
    return old,new,pnl(old),pnl(new)

old,new,a,b = audit(opens,closes)
assert audit([100]*3,[102,99,103])[3]==[0,-1,0]
for i in range(len(opens)):
    changed=closes.copy()
    changed[i]=2*opens[i]-closes[i]
    assert audit(opens,changed)[1][:i+1]==new[:i+1]
assert (sum(a),sum(b),sum(new))==(8,-5,4)
for name, flags, pnl in [('Cũ',old,a),('Sửa',new,b)]:
    print(name, pnl,'Tổng',sum(pnl),'Sau chi phí',round(sum(pnl)-sum(flags)*fee,2))
with Path(__file__).with_name('phien.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['session','open','close','old_position','new_position','old_points','new_points'])
    w.writerows(zip(range(1,len(a)+1),opens,closes,old,new,a,b))
