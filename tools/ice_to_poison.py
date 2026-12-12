"""PoE2 1.0 campaign, fixed-time target. Run python3 tools/ice_to_poison.py."""
from math import floor

# PoB ice respec fixtures. Cast, permafrost six hits, fragmentation six hits
# plus blast, then (interval, magazine, reload) twice, rapid hit and rate.
ICE = {
 32: (.620155, 370.44, 2121.7392, .520833, 2, .5, .520833, 2, .5, 59.409, 10.56),
 39: (.620155, 579.6, 3419.64, .537634, 1, .625, .537634, 2, .892857, 93.87, 10.23),
 45: (.620155, 730.8, 4820.76, .56101, 1, .652174, .56101, 2, .931677, 131.775, 9.80375),
 50: (.620155, 882, 5436.9, .56101, 1, .652174, .56101, 2, .931677, 140.805, 9.80375),
 53: (.620155, 1203.3, 7489.44, .543478, 1, .521739, .543478, 2, .652174, 205.485, 10.12),
 56: (.620155, 1203.3, 7489.44, .543478, 1, .324324, .543478, 2, .405405, 205.485, 10.12),
 67: (.620155, 1739.82, 12218.544, .668896, 1, .395349, .668896, 2, .494186, 316.185, 8.2225),
}
# Reference bow pDPS, quiver average physical, Toxic Growth and Gas Arrow levels
STAGES = {32:(55.4,2,7,7),39:(66,2,9,9),45:(60.5,2,11,9),
          50:(105.8,4.25,12,12),53:(118.2,3,12,12),
          56:(118.2,3,12,12),67:(124.65,3.25,14,12)}
# TG impact, explosion, charge requirement, GA impact, cloud, Poisonburst
GEM = {7:(.33,.52,71,.49,2.73,1.44),9:(.36,.58,129,.55,3.14,1.60),
       10:(.38,.60,171,.57,3.37,1.69),11:(.40,.63,225,.60,3.62,1.77),12:(.42,.66,295,.63,3.9,1.86),
       13:(.44,.69,383,.66,4.22,1.95),14:(.47,.72,494,.70,4.57,2.05)}


def ice(n, window, gap=2, filler=True, freeze=2, blasts=3):
    cast, p, f, pi, pc, pr, fi, fc, fr, rapid, hz = ICE[n]
    t = damage = 0
    while t < window:
        t += cast
        for shots, hit, interval, clip, reload in (
                (freeze,p,pi,pc,pr), (blasts,f,fi,fc,fr)):
            for i in range(shots):
                if i and not i % clip:
                    t += reload
                t += interval
                if t <= window:
                    damage += hit
        if filler and t < window:
            damage += rapid * floor(min(gap,window-t)*hz)
        t += gap
    return damage/window


def bow(n, window, pdps=None, overlap=2, delay=1.5, pf=True, chaos=0,
        aps=1.2, charged=4, third=False, escalate=False, quiver=None,
        mag_bonus=0, return_info=False, brutality=True, bonus_cap=0, concentrated=True, gas_level=None, growth_level=None, ice_tree=False, partial=False,
        skill_speed=0, gas_uptime=1):
    ref, flat, tg, ga = STAGES[n]
    imp, blast, need, *_, burst = GEM[growth_level or tg]
    arrow, cloud = GEM[gas_level or ga][3:5]
    base = ((ref if pdps is None else pdps)/aps +
            (flat if quiver is None else quiver))
    # 5% crit, +100% crit bonus. Vile Wounds for attacks after GA.
    proj = 1.81 + .90*(n>=39) + .15*(n>=45)
    hit = base*1.05
    speed = aps*(1.06-.05*(n>=39)+.14*(not pf)+skill_speed)
    mag = (1.55+.12*pf+.10*(n>=53)+.10*(n>=58)+.10*(n>=59)
           +.30*(n>=67)+mag_bonus)
    faster = 1+.05*sum(n>=i for i in [54,55,56,65])
    duration = 1.48-.2*(n>=57)+.08*(n>=64)+.08*(n>=66)
    cloud_time = 4.4
    if ice_tree:
        assert n == 50 and not pf
        proj, mag, faster, duration, cloud_time = 2.46, 1., 1., 1., 4.
    if partial:
        assert n == 50 and not ice_tree
        mag, duration = 1.10+.12*pf, 1.40
    cap = (2 - ice_tree + (n>=57) + escalate + bonus_cap)*(1+pf)
    # Cloud as-hit assumes Deadly Poison I hit penalty applies.
    poison = .2*mag*faster
    gas = base*proj*cloud*.75*1.75*poison
    gas_hit = hit*proj*arrow*.75
    # One impact per volley. Concentrated Area only credited to explosion.
    less, more = (.75,1.75) if third else (1,1)
    # Brutality II on physical-only damage.
    less *= 1.30 if brutality else 1.0
    impact = hit*(proj+.33)*imp*less
    explosion = hit*(proj+.33)*blast*(1.30 if concentrated else 1)*charged*less
    stack = explosion*poison*more
    if return_info:
        return dict(charge_seconds=need/gas, aps=speed, cloud=gas,
                    pb_2s=base*proj*burst*poison*2, cap=cap)
    # Refresh before a missed attack would let the cloud expire.
    events = []
    t = until = 0
    pending = []
    volleys = 0
    pattern = (overlap,) if isinstance(overlap,int) else overlap
    while t < window:
        t += 1/speed
        if t > window:
            break
        if t+1/speed > until:
            until = t+cloud_time
            events.append((t,gas_hit,0))
        else:
            pending = [v for v in pending if v[0]>t]
            events.append((t,impact,0))
            if len(pending)==3:
                events.remove(pending.pop(0))
            hits = pattern[volleys % len(pattern)]
            volleys += 1
            pending.append((t+delay, explosion*hits, hits))
            events.append(pending[-1])
    total = gas*gas_uptime*max(0,window-1/speed)*(1-chaos)
    active, recent, last = [], [], 0
    for t, direct, count in sorted(events+[(window,0,0)]):
        if t>window:
            break
        # Identical poisons. The latest cap expiries cover the next interval.
        total += stack*(1-chaos)*sum(min(t,u)-last for u in sorted(active)[-cap:])
        total += direct
        active = [u for u in active if u>t]
        recent = [u for u in recent if u>t-4]
        dur = duration+(.1*min(10,len(recent)) if n>=60 else 0)
        active.extend([t+4*dur*(.8 if escalate else 1)/((1+pf)*faster)]*count)
        recent.extend([t]*count)
        last = t
    return total/window


def threshold(n, window=20, target=None, **opts):
    # Linear only at fixed APS, detonation delay, charge and overlap.
    flat = opts.get('quiver',STAGES[n][1])*opts.get('aps',1.2)
    target = ice(n,window) if target is None else target
    return target/bow(n,window,100,**opts)*(100+flat)-flat


def mean_dps(fn,n,long=True,**kw):
    # Vary cut-off to avoid selecting a window just before or after an ice blast.
    times = range(160,241) if long else range(60,101)
    return sum(fn(n,t/10,**kw) for t in times)/len(times)


def match(n,long=True,ice_opts=None,**opts):
    target = mean_dps(ice,n,long,**(ice_opts or {}))
    flat = opts.get('quiver',STAGES[n][1])*opts.get('aps',1.2)
    return target/mean_dps(bow,n,long,pdps=100,**opts)*(100+flat)-flat


if __name__ == '__main__':
    print('points ref window ice bow change% break_even(1/2/3) deadeye2 tier1 brutal3')
    for n,(ref,*_) in STAGES.items():
        for long in [False,True]:
            x,y = mean_dps(ice,n,long),mean_dps(bow,n,long)
            print(n, ref, 'long' if long else 'short', round(x),round(y),
                  round(100*(y/x-1),1),*[round(match(n,long,**opts)) for opts in
                  (dict(overlap=1),{},dict(overlap=3),dict(pf=False),
                   dict(brutality=False,escalate=True),dict(escalate=True))])
    print('50 points, pDPS 105.8, short/long DPS')
    for opts in [dict(pf=False,ice_tree=True),dict(pf=False,partial=True),
                 dict(pf=False),dict(),dict(chaos=.2,delay=2.2),
                 dict(aps=1.15,bonus_cap=1)]:
        print(opts, *[round(mean_dps(bow,50,k,**opts)) for k in (False,True)])
    for n in STAGES:
        for long in [False,True]:
            dps = mean_dps(bow,n,long,pdps=match(n,long))
            assert abs(dps-mean_dps(ice,n,long)) < .001


# Second trial at ~42, 47 regular passives. Treat 120 as listed damage/sec,
# 1.65 base APS, 62 physical + 11 cold average, single bolt, 0.70 base reload.
# PoB projectile per pellet and separate blast. Use Point Blank only on pellets.
def trial_ice(shots=(6,8), gem=11, pf=False, base_reload=.70, scale=1):
    pellet, blast = {10:(134.4,3703.14), 11:(140.7,3941.28)}[gem]
    speed, near = (1.01,1.) if pf else (1.15,1.2)
    shot_time = 1/(1.65*speed)
    reload = base_reload/speed
    damage = elapsed = 0
    for count in shots:
        elapsed += .8/(speed+.14) + (count+3)*shot_time + (count-1)*reload + reload/.7
        damage += near*6*(count*120.75 + 3*pellet) + 3*blast
    return elapsed, damage*scale


def trial(shots=(6,8), gem=11, scale=1, pdps=75, **opts):
    time, health = trial_ice(shots,gem,scale=scale)
    # The full poison route has the same damage passives at 45 and 47.
    args = dict(growth_level=gem,gas_level=9,skill_speed=.04)
    args.update(opts)
    def total(t,d):
        return bow(45,t,pdps=d,**args)*t
    flat = args.get('quiver',2)*args.get('aps',1.2)
    equal = health/total(time,100)*(100+flat)-flat
    lo,hi = 0.,time
    while total(hi,pdps) < health:
        hi *= 2
        if hi > 600:
            raise ValueError("Fight exceeds 600 seconds")
    for _ in range(30):
        mid = (lo+hi)/2
        if total(mid,pdps)<health:
            lo = mid
        else:
            hi = mid
    assert abs(total(time,equal)-health)<.01
    return dict(ice_s=time,bow_s=hi,break_even=equal,
                ice_dps=health/time,bow_dps=total(time,pdps)/time)


if __name__ == '__main__':
    print('Second trial, 75 physical DPS bow. Timings are seconds.')
    for shots in [(6,8),(7,9,11),(4,5),(2,2)]:
        for overlap in [1,(1,2),2]:
            print(shots,overlap,{k:round(v,1) for k,v in trial(shots,overlap=overlap).items()})
