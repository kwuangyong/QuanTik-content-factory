from facts import generate
from replay import ROOT,read
import re,json,math
def build():
    team=(ROOT/'org-chart.md').read_text()
    counts={}
    for key in 'REKT':
        roles=[]
        for a,b in re.findall(rf'^\| {key}(\d+)(?:–{key}(\d+))? \|',team,re.M):
            roles.extend(range(int(a),int(b or a)+1))
        assert roles==list(range(1,len(roles)+1)) and roles
        counts[key]=len(roles)
    assert len(set(counts.values()))==1 and sum(counts.values())==int(re.search(r'\((\d+) agent\)',team)[1])
    facts=generate()
    assert round(facts['MDD'],2)==round(facts['REBOUND'],2)
    facts.update(VON_BAN_DAU=facts['START'],SO_AGENT=sum(counts.values()),AGENT_MOI_PHONG=counts['R'],CHUYEN_VIEN=counts['R']-1,FACT_13F_HAN_NOP=45,
        SHORT_THOUSAND=math.floor(facts['SHORTFALL']/1000)*1000,LOSS2_THOUSAND=math.floor(facts['LOSS2']/1000)*1000,LOW_CEIL=math.ceil(facts['LOW']/1000)*1000)
    def fmt(k):
        if k in ['MDD','REBOUND','SPY_LOSS','NET']:return f'{facts[k]:.2f}%'.replace('.',',')
        if k=='INITIAL_FALL':return f'{facts[k]:.1f}%'.replace('.',',')
        if k=='GAP_SHARE':return f'{facts[k]:.0f}%'
        return f'{round(float(facts[k])):,}'.replace(',','.')
    source=(ROOT/'script-v5.md').read_text()
    words={k:fmt(k) for k in sorted(set(re.findall(r'{(\w+)}',source)))}
    (ROOT/'words.json').write_text(json.dumps(words,indent=2))
    filled=source.format_map(words)
    (ROOT/'script-filled.md').write_text(filled)
    return filled,words
if __name__=='__main__':build()
