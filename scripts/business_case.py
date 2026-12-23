"""One source for every business number in the deck, one-pager and workbook."""
AGENT_USD_MIN=0.06      # Bolna account rate: voice 3.5c + network 0.5c + platform 2c
FX=92                   # estimate, implied by a Nov-Dec 2026 vendor page: 6.00c = about Rs 5.52
HOMES=15_400_000        # Airtel Q2 FY27 media release, 5 Nov 2026
MIN=4                   # estimate until voice logs exist
AGENT=AGENT_USD_MIN*FX*MIN
CASES={ # contact rate/month, no-internet share, completed without a human, USD per agent hour, calls per hour, setup Rs
'Low':(.03,.25,.40,6,6,30_000_000),'Base':(.05,.35,.50,6,4,20_000_000),'High':(.07,.45,.60,8,4,15_000_000)}
def run(c):
    r,s,d,h,n,setup=CASES[c]; calls=HOMES*r; scope=calls*s; human=h/n*FX
    save=scope*d*(human-AGENT)-scope*(1-d)*AGENT
    return dict(calls=calls,scope=scope,done=d,human=human,agent=AGENT,today=scope*human,save=save,setup=setup,payback=setup/save,breakeven=AGENT/human)
if __name__=='__main__':
    for c in CASES: print(c,{k:round(v,3) for k,v in run(c).items()})
