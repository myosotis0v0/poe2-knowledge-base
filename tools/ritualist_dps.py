"""Expected Plasma Blast damage against one target, from a loaded, uncharged start."""
import argparse
import csv
from math import comb, isfinite
import sys


def expected_strongest(shots, chance):
    """Largest live bleed as a fraction of a nominal hit (10% crit, double damage)."""
    result = 0.0
    for k in range(1, shots + 1):
        # When any crit bleeds, even the weakest crit beats the strongest normal.
        critical = comb(shots, k) * (.1 * chance) ** k * (1 - .1 * chance) ** (shots - k)
        # Otherwise exactly k hits caused a normal bleed, and the rest did not bleed.
        normal = comb(shots, k) * (.9 * chance) ** k * (1 - chance) ** (shots - k)
        mean_max_roll = .8 + .4 * k / (k + 1)
        result += (2 * critical + normal) * mean_max_roll
    return result


def shot_times(seconds, mobile, charge, reload_time):
    impacts = []
    ready = 0.0
    for start in (range(0, seconds, 6) if mobile else (0,)):
        end = min(start + 4, seconds) if mobile else seconds
        impact = max(start, ready) + charge
        while impact <= end + 1e-9:
            impacts.append(min(impact, end))
            ready = impact + reload_time
            impact = ready + charge
    return impacts


def simulate(seconds, mobile, chance, hit, charge, reload_time):
    shots = shot_times(seconds, mobile, charge, reload_time)
    direct = len(shots) * hit * 1.1 / seconds
    edges = sorted({0, seconds, *shots, *(min(t + 8, seconds) for t in shots)})
    bleed = uptime = 0.0
    for start, end in zip(edges, edges[1:]):
        mid = (start + end) / 2
        live = sum(t <= mid < t + 8 for t in shots)
        share = (end - start) / seconds
        bleed += share * expected_strongest(live, chance) * hit * .30 * 2 * 1.29
        uptime += share * (1 - (1 - chance) ** live)
    return len(shots), direct, bleed, direct + bleed, uptime, (1 - chance) ** len(shots)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--weapon', type=float, default=300, help='mean eligible base damage')
    parser.add_argument('--charge', type=float, default=2 + 1 / 1.55, help='seconds per full charge')
    parser.add_argument('--reload', type=float, default=.5, help='seconds between releases and the next charge')
    parser.add_argument('--chance', type=float, nargs='+', default=[0, .1, .25, .5, 1])
    args = parser.parse_args()
    if (not all(isfinite(x) for x in (args.weapon, args.charge, args.reload))
            or args.weapon < 0 or args.charge <= 0 or args.reload < 0
            or any(not 0 <= x <= 1 for x in args.chance)):
        parser.error('Invalid weapon damage, timing or probability.')
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(['mobile', 'seconds', 'inflict_chance', 'shots', 'hit_dps', 'bleed_dps',
                     'total_dps', 'bleed_uptime', 'chance_no_bleed'])
    for mobile in (False, True):
        for seconds in (8, 30):
            for chance in args.chance:
                values = simulate(seconds, mobile, chance, 33.89 * args.weapon, args.charge, args.reload)
                writer.writerow([int(mobile), seconds, chance, *(round(v, 5) for v in values)])


if __name__ == '__main__':
    main()
