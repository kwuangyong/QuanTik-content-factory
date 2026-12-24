"""Compile the editorial script into scene cues. No external dependencies."""
import json
import re
from pathlib import Path
from math import sqrt
from decimal import Decimal as D

root = Path(__file__).resolve().parent
source = "https://www.bis.org/publ/mktc09.htm"
facts = {k: dict(value=v, source=source) for k, v in
         dict(date="ngày 7 tháng 10 năm 2016", drop=9).items()}
facts["turnover"] = dict(value=9600, unit="tỷ USD mỗi ngày, tháng 4/2025", source="https://www.bis.org/statistics/rpfx25_fx.htm")
mu, vol = 10, 15
snr = []
for label, n in zip(["Năm", "Ngày", "Giờ", "Phút"], [1, 252, 252*24, 252*24*60]):
    signal, noise = mu/n, vol/sqrt(n)
    snr.append(dict(label=label, mean_pct=signal, sd_pct=noise, snr=signal/noise))

bid, ask, new = map(D, ["1.08400", "1.08402", "1.08300"])
pip = D("0.0001")
size = 10
units = size * 10**6
gross, loss = (ask-bid)*units, (bid-new)*units
inventory = [10, 20, 50]
total = sum(inventory)
perpip = total*10**6*pip
move = (bid-new)/pip
book = [dict(price=f"{D('1.2600')-i*pip:.4f}", normal=a, thin=b)
        for i, (a,b) in enumerate(zip([50,40,35,30,25,20],[0,0,0,1,2,3]))]
edge, cost, fee, slip = map(D, ["0.8","0.5","0.2","0.3"])
net = edge-cost-fee-slip
values = dict(mu=mu, vol=vol, ratio=round(1/snr[-1]["snr"]), bid=str(bid),
              ask=str(ask), new=str(new), size=size, spread=(ask-bid)/pip,
              gross=gross, loss=loss, multiple=loss/gross, move=move, total=total,
              perpip=perpip, gbploss=perpip*move, depth=book[0]["normal"],
              remaining=size-sum(row["thin"] for row in book),
              edge=edge, cost=cost, fee=fee, slip=slip, negative=-net,
              **{k:v["value"] for k,v in facts.items()})
assert net < 0 and values["remaining"] > 0 and values["depth"] >= size
def vi(v):
    return format(v.normalize(), "f").replace(".", ",") if isinstance(v,D) else str(v)

script = (root/"script.md").read_text().format(**{k:vi(v) for k,v in values.items()})
title, *parts = script.split("\n## ")
scenes = []
for part in parts:
    header, cue, voice = part.strip().split("\n", 2)
    start, name = header.split(" | ")
    m,s = map(int,start.split(":"))
    scenes.append(dict(start_hint_s=60*m+s, name=name, visual=cue.removeprefix("> "),
                       voice=voice.strip()))
assert all(a["start_hint_s"] < b["start_hint_s"] for a,b in zip(scenes,scenes[1:]))
assert not re.search(r"[{}]",script)
if __name__ == "__main__":
    print(json.dumps(dict(title=title.lstrip("# ").strip(), facts=facts, values=values,
                          snr=snr, inventory=inventory, book=book, scenes=scenes),
                     default=str, ensure_ascii=False, indent=2))
