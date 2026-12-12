"""1.0 - one flask on first cloud refresh. All times in seconds. Compare to Relentless Pursuit."""
def run(w, acid=True, swap=.5, hits=(1,2), supports=3, acid_feeds=True, degree=.3, refreshed=True, cap=4, info=False, pause=0):
    bow=133
    proj=2.86
    poison=.2*1.67
    gas=bow*3.62*proj*poison*1.3125
    impact=bow*1.05*3.19*.44*1.30
    explosion=bow*1.05*3.19*.69*4*1.30*1.30
    stack=explosion*poison
    interval=1/(1.35*(1.01+.04*(not acid)))
    dur=2.96
    bottle_time=.714/.85/1.01
    # actions: gas, 4 TG, acid or gas, then TG until next refresh
    events=[]
    def add(t,kind,d=0):
        if t<=w:events.append((t,kind,d))
    t=expiry=cast=wave=0
    while t<w:
        if acid and cast==5:
            t+=swap/2+bottle_time
            add(t,'flask')
            if acid_feeds:expiry=t+6.0
            t+=swap/2+pause
        elif t+2*interval>expiry:
            t+=interval
            add(t,'gas',bow*1.05*.6*proj*.75)
            expiry=t+4.4
        else:
            t+=interval
            add(t,'impact',impact)
            add(t+1.5,'burst',hits[wave%len(hits)])
            wave+=1
        cast+=1
    active=[];converted=[];clouds=[];last=dmg=0
    add(w,'stop')
    for t,k,d in sorted(events):
        dmg+=stack*sum(min(t,u)-last for u in sorted(active)[-cap:]+converted)
        # only one cloud poison at each instant
        for end,rate in sorted(clouds,key=lambda c:-c[1]):
            if last<min(end,t):
                dmg+=(min(end,t)-last)*rate
                last=min(end,t)
        last=t
        active=[u for u in active if u>t]
        converted=[u for u in converted if u>t]
        if k=='burst':
            dmg+=explosion*d
            active.extend([t+dur]*d)
        elif k=='flask':
            count=min(cap,len(active))
            if refreshed:
                converted.extend([t+dur]*count)
            else:converted.extend(sorted(active)[-cap:])
            active=[]
            factor=(1.30 if supports>=1 else 1)*(.75 if supports>=2 else 1)*(1.30 if supports>=3 else 1)
            dmg+=140.5*1.81*3.19*factor*1.05
            rate=140.5*3.50*proj*poison*factor*(1.75 if supports>=2 else 1)*(1+degree*count)
            if info:print(t,count,rate,gas)
            if count:clouds.append((t+6,rate))
        else:
            dmg+=d
            if k=='gas':clouds.append((t+4.4,gas))
    return dmg

def ttk(**kw):
    lo,hi=0,50
    for i in range(35):
        mid=(lo+hi)/2
        if run(mid,**kw)<41897.52:lo=mid
        else:hi=mid
    return round(hi,2)
def mean(a,b,**kw):
    return sum(run(v/10,**kw)/(v/10) for v in range(a*10,b*10+1))/((b-a)*10+1)
if __name__=='__main__':
    for hits in [(1,2),(2,),(1,)]:
        base=mean(6,10,hits=hits,acid=False)
        base2=mean(10,14,hits=hits,acid=False)
        print(hits,'base',base,base2,ttk(hits=hits,acid=False))
        for opts in [dict(),dict(swap=0),dict(swap=1),dict(supports=0),dict(supports=1),dict(supports=2),dict(acid_feeds=False),dict(swap=1,acid_feeds=False),dict(swap=1,acid_feeds=False,refreshed=False),dict(degree=.2)]:
            print(opts,ttk(hits=hits,**opts),round(100*(mean(6,10,hits=hits,**opts)/base-1),1),round(100*(mean(10,14,hits=hits,**opts)/base2-1),1))
        run(10,hits=hits,info=True)
