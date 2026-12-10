"""Finite-window single-target PoE2 DPS scenarios. Python 3.10+, standard library."""
import argparse
from bisect import bisect_right
import csv
import math
import random
import statistics
import sys
from collections import defaultdict
from dataclasses import dataclass, replace

BUILDS = ("bow", "pods", "daggers", "assassin", "rake", "reap")
PARTS = ("hit", "poison", "necro", "vine", "bleed", "payoff", "corrupt")
WINDOWS = (8, 30)


@dataclass(frozen=True)
class Inputs:
    weapon: float = 300.0       # Mean eligible physical damage before skill coefficient
    bow_rate: float = 2.0       # Completed actions per second while attacking
    knife_rate: float = 1.7     # After Viper Strike's attack speed multiplier
    rake_rate: float = 1.2      # Effective rate including added attack time
    reap_rate: float = 1.0
    reap_hit: float = 499.5
    viper_scale: float = 1.0    # Relative to published level 13 skill coefficients
    crit: float = 0.10          # Effective attack crit; use a fixed input per weapon
    spell_crit: float = 0.15
    crit_multi: float = 2.0
    dot_taken: float = 1.0      # Net multiplier on the target, not double-counted on vines
    hit_taken: float = 1.0
    chaos_res: float = 0.0     # Effective resistance after any curse, percent
    swift: int = 0              # Swift Affliction II on primary skill only
    poison_magnitude: float = 1.0
    bleed_magnitude: float = 1.29   # Level 20 Herald of Blood with no other increases
    aggravate: float = 0.0      # Probability that a newly inflicted bleed is aggravated
    pod_delay: float = 1.25     # Measured/assumed detonation delay, seconds
    pod_hits: int = 2           # Of four pods in one volley
    pod_power: float = 2.0      # Realised explosion multiplier from stored poison
    hunt_interval: float = 6.0
    cb_amount: float = 0.0      # Corrupted Blood actually applied per Exsanguinate cast
    cb_interval: float = 6.0    # Cast replaces a damaging action
    target_life: float = 1e7
    idol: int = 1               # Bow only. +1 global normal poison, 10% slower
    toxicity: int = 1           # Pathfinder only
    dash_bonus: float = 1.0     # Up to +100% at zero quality on a fresh approach

    chayula: int = 0            # 1 immediate Potency I, 2 delayed Resonance
    pickup: float = 0.7         # Chance to collect each manifested remnant
    tree_effect: float = .20    # Two +10% small passives as on the 0.5 tree
    extra_remnant: float = .45  # Abundant I + the old 5/10/5% cluster
    double_remnant: float = .15 # Empowering Remnants
    gear_effect: float = 0.0
    acid_interval: float = 0.0  # Optional conversion-only test on Pathfinder bow
    acid_refresh_old: int = 0    # Sensitivity to refreshing previous converted poisons


def purple_flames(c, seed):
    """Application times from a cold start. Separate RNG keeps weapon rolls paired."""
    rng = random.Random(seed)
    activations = []
    for i in range(1, 26):
        generated = 1 + (rng.random() < c.extra_remnant)
        for _ in range(generated):
            if rng.random() < c.pickup:
                activate = round(i * 1.21 + (5 if c.chayula == 2 else 0), 8)
                activations.append(activate)
                if rng.random() < c.double_remnant:
                    activations.append(activate)
    return activations


def flame_bonus(c, activations, t):
    stacks = min(10, bisect_right(activations, t) - bisect_right(activations, t - 8))
    support = .40 if c.chayula == 2 else .25
    return stacks * .07 * (1 + .50 + .15 + .50 + support + c.tree_effect + c.gear_effect)


def schedule(build, mobile, c):
    """Impacts in (0,30]. Fresh actions must fit before the next forced downtime."""
    rate = (c.bow_rate if build in ("bow", "pods") else c.knife_rate
            if build in ("daggers", "assassin") else c.rake_rate if build == "rake" else c.reap_rate)
    duration = 1 / rate
    events = defaultdict(list)
    gas = vine = hunt = cb = 0.0
    next_acid = 3.0
    t = 0.0
    pod_volleys = []
    for start in (range(0, 30, 6) if mobile else [0]):
        t = float(start)
        end = start + 4 if mobile else 30
        fresh = True
        while round(t + duration, 9) <= end:
            t = round(t + duration, 9)
            if build in ("bow", "pods"):
                if t >= gas:
                    skill, gas = "gas", t + 4
                elif t >= vine:
                    skill, vine = "vine", t + 12
                elif c.acid_interval and t >= next_acid:
                    skill, next_acid = "acid", t + c.acid_interval
                else:
                    skill = "arrow" if build == "bow" else "plant"
                    if skill == "plant":
                        pod_volleys = [p for p in pod_volleys if p[1] > t]
                        if len(pod_volleys) == 3:
                            # Removing the oldest four keeps the 12-pustule limit.
                            old = pod_volleys.pop(0)
                            events[old[1]].remove(("explode", False))
                        boom = round(t + c.pod_delay, 9)
                        events[boom].append(("explode", False))
                        pod_volleys.append((t, boom))
            elif build in ("rake", "reap") and c.cb_amount > 0 and t >= cb:
                skill, cb = "exsanguinate", t + c.cb_interval
            elif build == "rake" and hunt and t >= hunt:
                skill, hunt = "hunt", t + c.hunt_interval
            else:
                skill = build
                if skill == "rake" and hunt == 0:
                    hunt = t + c.hunt_interval
            events[t].append((skill, fresh))
            if skill in ("rake", "daggers", "assassin"):
                fresh = False
    return events


def trial(build, mobile, chance, c, events, seed):
    rng = random.Random(seed)
    totals = {w: [0.] * len(PARTS) for w in WINDOWS}
    poisons, necros, bleeds, weakness = [], [], [], []
    gas_end = vine_end = gas_power = 0.
    lost = corrupt = 0.
    dual = build == "daggers"
    bow = build in ("bow", "pods")
    path = (bow or dual) and c.toxicity and not c.chayula
    speed = 1 - 0.1 * c.idol if bow else 1.
    cap = (1 + (c.idol if bow else int(dual))) * (2 if path else 1)
    duration = 4 * (0.5 if path else 1) / speed
    swift_time = .9 if c.swift else 1.
    swift_power = 1.3 if c.swift else 1.
    chaos_factor = 1 - c.chaos_res / 100
    timeline = sorted(set([0, 8, 30] + list(events) +
                          ([v for k in range(0, 30, 6) for v in (k, k + 4)] if mobile else [])))
    moving = lambda t: mobile and t % 6 >= 4

    activations = purple_flames(c, seed + 700001) if c.chayula else []
    extra = 0.

    def attack_damage(hit):
        return hit * (c.hit_taken + extra * chaos_factor) / (1 + extra)

    def weapon_hit(coeff):
        return (1 + extra) * c.weapon * coeff * rng.uniform(.8, 1.2) * (c.crit_multi if rng.random() < c.crit else 1)

    def credit(t, index, amount):
        for w in WINDOWS:
            if t <= w:
                totals[w][index] += amount

    def entry(t, index, damage):
        nonlocal corrupt
        credit(t, index, damage)
        if corrupt and damage > 0:
            extra = min(corrupt, damage)
            corrupt -= extra
            credit(t, 6, extra)

    def add_poison(t, hit, magnitude=1, primary=True):
        time = duration * (swift_time if primary else 1.)
        power = magnitude * (swift_power if primary else 1.)
        poisons.append((t + time, .2 * hit * power * speed * c.poison_magnitude))

    def add_bleed(t, physical, primary=True):
        time = 8 * (swift_time if primary else 1.)
        power = c.bleed_magnitude * (swift_power if primary else 1.)
        bleeds.append((t + time, .3 * physical * power, rng.random() < c.aggravate))

    previous = 0.
    for t in timeline:
        if t > 30:
            break
        # All effects are constant between these boundaries, including the two windows.
        cuts = {previous, t}
        for timestamp in [gas_end, vine_end] + [e[0] for e in poisons + bleeds] + [
                x for start, end, _ in necros for x in (start, end)]:
            if previous < timestamp < t:
                cuts.add(timestamp)
        left = previous
        for right in sorted(cuts):
            if right <= left:
                continue
            mid = (left + right) / 2
            elapsed = (right - left) * c.dot_taken
            field = not moving(mid)
            cloud_active = mid < gas_end
            regular = sorted((v for end, v in poisons if end > mid), reverse=True)
            entry(right, 1, elapsed * chaos_factor * sum(regular[:cap]))
            repeats = sum(v for start, end, v in necros if start <= mid < end)
            entry(right, 2, elapsed * chaos_factor * (repeats + (gas_power if field and cloud_active else 0)))
            if field and mid < vine_end:
                entry(right, 3, elapsed * chaos_factor * (271.3 + (.67 * gas_power if cloud_active else 0)))
            bleed = max((v * (2 if agg or moving(mid) else 1) for end, v, agg in bleeds if end > mid), default=0)
            entry(right, 4, elapsed * bleed)
            lost += elapsed * bleed
            left = right
        previous = t
        poisons = [e for e in poisons if e[0] > t + 1e-8]
        bleeds = [e for e in bleeds if e[0] > t + 1e-8]
        necros = [e for e in necros if e[1] > t]
        extra = flame_bonus(c, activations, t) if c.chayula else 0.
        for skill, fresh in events.get(t, []):
            if skill == "exsanguinate":
                corrupt = min(c.target_life / 2, corrupt + c.cb_amount)
            elif skill == "acid":
                # Only currently damaging regular poisons. Cloud and flask hit need new data.
                expiry = t + duration
                if c.acid_refresh_old:
                    necros = [(start, expiry, v) for start, _, v in necros]
                active = sorted((v for _, v in poisons), reverse=True)[:cap]
                necros.extend((t, expiry, v) for v in active)
                poisons.clear()
            elif skill in ("gas", "vine", "arrow"):
                coeff = {"gas": .94, "vine": 2.18, "arrow": 2.74}[skill]
                hit = weapon_hit(coeff)
                entry(t, 0, attack_damage(hit))
                if rng.random() < chance:
                    add_poison(t, hit, primary=(skill == "arrow"))
                if skill == "gas":
                    gas_end = t + 4
                    gas_power = .2 * (1 + extra) * c.weapon * 7.79 * speed * c.poison_magnitude
                elif skill == "vine":
                    vine_end = t + 12
                else:
                    add_poison(t, hit)
            elif skill == "plant":
                pass  # Ground placement. Only the damaging explosions enter this scenario.
            elif skill == "explode":
                if mobile and moving(t):
                    continue
                for _ in range(c.pod_hits):
                    hit = weapon_hit(.93 * c.pod_power)
                    entry(t, 0, attack_damage(hit))
                    add_poison(t, hit)
            elif skill in ("daggers", "assassin"):
                # Single dagger on Assassin, two equal weapons on Pathfinder.
                hits = [weapon_hit(1.64 * c.viper_scale * (.75 if dual else 1)) for _ in range(2 if dual else 1)]
                pairs = [(h, 2) for h in hits]
                if fresh:
                    pairs.append((weapon_hit(.59 * c.viper_scale), 3))
                for hit, mult in pairs:
                    hit *= 1.15 if not dual else 1  # Assassin also allocates Reaper's Touch vs unique
                    entry(t, 0, attack_damage(hit))
                    if dual:
                        add_poison(t, hit, mult)
                    elif not poisons:
                        expiry = t + 4 * swift_time / 1.3
                        potency = .2 * hit * mult * 1.3 * c.poison_magnitude * swift_power
                        poisons.append((expiry, potency))
                        if rng.random() < .2:
                            necros.append((expiry, expiry + 20, potency))
            elif skill == "rake":
                hit = weapon_hit(1.81 * (1 + c.dash_bonus * fresh))
                entry(t, 0, hit * c.hit_taken)
                add_bleed(t, hit)
            elif skill == "hunt":
                had_loss = lost > 0
                hunt_hits = [weapon_hit(2.43)]
                if had_loss:
                    hunt_hits.append(weapon_hit(4.87))
                    credit(t, 5, .25 * lost)
                    lost = 0
                    bleeds.clear()
                for hit in hunt_hits:
                    entry(t, 0, hit * c.hit_taken)
                    if rng.random() < chance:
                        add_bleed(t, hit, primary=False)
            elif skill == "reap":
                weakness = [end for end in weakness if end > t]
                crit = rng.random() < min(1., c.spell_crit + .01 * min(10, len(weakness)))
                hit = c.reap_hit * rng.uniform(.8, 1.2) * (c.crit_multi if crit else 1)
                entry(t, 0, hit * c.hit_taken)
                if rng.random() < chance:
                    add_bleed(t, hit)
                weakness.append(t + 6)
    return {w: [v / w for v in amounts] for w, amounts in totals.items()}


def simulate(build, mobile, chance, c, trials, seed):
    events = schedule(build, mobile, c)
    samples = [trial(build, mobile, chance, c, events, seed + i) for i in range(trials)]
    for w in WINDOWS:
        parts = [statistics.fmean(a) for a in zip(*(s[w] for s in samples))]
        ordered = sorted(sum(s[w]) for s in samples)
        yield [("chayula-" + build) if c.chayula else build, int(mobile), chance, w, *parts, sum(parts),
               ordered[int(.1 * (trials - 1))], ordered[int(.9 * (trials - 1))]]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--trials", type=int, default=500)
    p.add_argument("--seed", type=int, default=1208)
    p.add_argument("--builds", nargs="+", choices=BUILDS, default=BUILDS)
    p.add_argument("--chance", nargs="+", type=float, default=[0, .1, .25, .5])
    p.add_argument("--set", nargs="*", default=[], metavar="FIELD=VALUE", help=str(Inputs()))
    args = p.parse_args()
    c = Inputs()
    for pair in args.set:
        name, raw = pair.split("=", 1)
        c = replace(c, **{name: type(getattr(c, name))(raw)})
    if (args.trials < 1 or any(not 0 <= x <= 1 for x in args.chance) or
        not all(math.isfinite(v) and (v >= 0 or k == "chaos_res") for k, v in vars(c).items()) or c.chaos_res > 100 or
        (c.acid_interval and (args.builds != ["bow"] or c.chayula or c.swift)) or
        c.acid_refresh_old not in (0, 1) or c.chayula not in (0, 1, 2) or max(c.pickup, c.double_remnant, c.extra_remnant) > 1 or
        (c.chayula and any(b not in ("bow", "pods", "daggers") for b in args.builds)) or
        min(c.bow_rate, c.knife_rate, c.rake_rate, c.reap_rate, c.pod_delay, c.cb_interval, c.hunt_interval) <= 0 or
        max(c.bow_rate, c.knife_rate, c.rake_rate, c.reap_rate) > 100 or
        not 0 <= c.pod_hits <= 4 or max(c.crit, c.spell_crit, c.aggravate, c.idol, c.toxicity, c.swift) > 1):
        p.error("Invalid chance, rate, trial count or model parameter.")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["build", "mobile", "gear_chance", "seconds", *PARTS, "total", "p10", "p90"])
    for build in args.builds:
        for mobile in (False, True):
            for chance in args.chance:
                for row in simulate(build, mobile, chance, c, args.trials, args.seed):
                    writer.writerow([round(v, 4) if isinstance(v, float) else v for v in row])


if __name__ == "__main__":
    main()
