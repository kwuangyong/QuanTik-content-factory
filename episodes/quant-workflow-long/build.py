import json
import re
from itertools import combinations
from pathlib import Path
from statistics import mean

root = Path(__file__).resolve().parent
skill = root.parents[1]/'.claude/skills/quantik-video-factory'

def values():
    data = json.loads((skill/'episodes/01-quant-workflow.json').read_text())['example']
    threshold = data['signal_threshold_bps']
    rows = list(zip(data['signal_day_close_to_close_bps'], data['strategy_gross_bps'],
                    data['index_returns_bps'], strict=True))
    hits = [(g,i) for r,g,i in rows if r >= threshold]
    gross, index = map(mean, zip(*hits))
    fee = data['round_trip_cost_bps']
    net = gross-fee
    assert net > 0 and net < index
    budget, limit, lot, held, filled = 25_000_000, 30_000, 100, 200, 400
    target = budget//(limit*lot)*lot
    order = target-held
    position, pending = held+filled, order-filled
    assert 0 < filled < order and target-position-pending == 0
    assert target*limit <= budget < (target+lot)*limit
    # Deliberate look-ahead error for the retrospective slide only.
    kept = [g-i-fee for g,i in hits if i > 0]
    excluded = [g-i-fee for g,i in hits if i <= 0]
    assert mean(kept) > 0 and sum(kept+excluded) == len(hits)*(net-index)
    # The hindsight filter lands on the best possible way to drop that many rows.
    edges = [g-i-fee for g,i in hits]
    ways = list(combinations(edges, len(kept)))
    assert mean(kept) == max(map(mean, ways))
    assert position+pending == target and position+2*pending > target
    # A limit check that ignores pending orders passes the duplicate, yet both fills breach the budget.
    assert (position+pending)*limit <= budget < (target+pending)*limit
    return dict(pretty=mean(kept), kept=len(kept), removed=len(excluded),
                lost=abs(sum(excluded)), total=sum(kept), n=len(rows), count=len(hits), pct=threshold//100, unit='0,01',
                first=hits[0][0], ref=hits[0][1], edge=hits[0][0]-fee-hits[0][1],
                gross=gross, index=index, fee=fee, net=net, gap=index-net, cross=gross-index,
                budget=budget//10**6, limit=limit//1000, lot=lot, held=held, target=target,
                order=order, filled=filled, position=position, pending=pending,
                cost=target*limit//10**6, duplicate=target+pending,
                over=(target+pending)*limit//10**6, ways=len(ways),
                table='\n'.join(f'| {r} | {g} | {i} | {g-i-fee if r>=threshold else "Loại"} |'
                                for r,g,i in rows))

if __name__ == '__main__':
    template = (root/'script.md').read_text()
    speech = '\n'.join(line for line in template.splitlines() if line.startswith('> '))
    assert not re.search(r'\d',re.sub(r'{\w+}', '', speech))
    result = template.format(**values())
    policy = next((root.parents[1]/'.claude/skills').glob('*/brand/compliance.md')).read_text()
    disclaimer = next(line for line in policy.splitlines() if line.startswith("Nội dung giáo dục về"))
    assert result.strip().endswith(disclaimer)
    body = result.strip().removesuffix(disclaimer)
    for phrase in policy.split('```text')[1].split('```')[0].strip().splitlines():
        assert phrase.lower() not in body.lower(), phrase
    assert 'Nội dung giáo dục về phương pháp định lượng' in result
    (root/'storyboard.md').write_text(result)
    print(len(speech.split()), "tokens")
