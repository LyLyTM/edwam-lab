from fractions import Fraction

import edwam_lab as e


def pct(x: Fraction) -> str:
    return f"{float(x) * 100:.2f}%"


print("== 1. Headline speedups ==")
for name, s in [("LIBERO", e.LIBERO), ("RoboTwin 2.0", e.ROBOTWIN)]:
    lo, hi = e.rounding_interval(s)
    print(f"{name}: {float(s)}x  remaining {pct(e.time_remaining(s))}  "
          f"saved {pct(e.time_saved(s))}  rounding [{float(lo)}, {float(hi)})")
print(f"benchmark ratio RoboTwin/LIBERO = {e.benchmark_ratio()} "
      f"= {float(e.benchmark_ratio()):.4f}x")

print("\n== 2. Amdahl: denoising share needed ==")
for name, s in [("LIBERO", e.LIBERO), ("RoboTwin 2.0", e.ROBOTWIN)]:
    print(f"{name}: denoising must be >= {pct(e.amdahl_min_denoising_fraction(s))} "
          f"of whole-policy time")
for f in [Fraction(3, 5), Fraction(7, 10), Fraction(4, 5), Fraction(9, 10), Fraction(1)]:
    row = []
    for s in (e.LIBERO, e.ROBOTWIN):
        try:
            cut = e.required_denoising_cut(s, f)
            row.append(pct(cut) if cut <= 1 else "impossible")
        except ZeroDivisionError:
            row.append("impossible")
    print(f"f={pct(f)}: denoising cut needed LIBERO {row[0]}, RoboTwin {row[1]}")

print("\n== 3. Executed-step fraction (constant per-step cost) ==")
for f in [Fraction(4, 5), Fraction(9, 10), Fraction(1)]:
    print(f"f={pct(f)}: LIBERO {pct(e.executed_step_fraction(e.LIBERO, f))} of steps, "
          f"RoboTwin {pct(e.executed_step_fraction(e.ROBOTWIN, f))}")

print("\n== 4. 'Mean speedup' ambiguity (toy) ==")
pairs = [(Fraction(50), Fraction(100)), (Fraction(10), Fraction(34))]
print(f"mean of ratios {float(e.mean_of_ratios(pairs)):.4f}x vs "
      f"ratio of means {float(e.ratio_of_means(pairs)):.4f}x")

print("\n== 5. 'Average success not reduced' hides per-task drops (toy) ==")
avg, lo, hi = e.toy_average_success_hides_drops()
print(f"10 tasks, half +4pp half -4pp: average change {avg}pp, range [{lo}, {hi}]pp")
for n in (50, 100, 500, 1000):
    print(f"n={n} episodes/group: ~95% detectable diff "
          f"{e.detectable_diff_pp(n):.2f}pp at p=0.5")

print("\n== 6. Absolute latency is not printed: same 3.5x, different robots ==")
for base_ms in (35, 175, 350, 1050):
    new = Fraction(base_ms) / e.ROBOTWIN
    print(f"baseline {base_ms}ms -> {float(new):.1f}ms = "
          f"{float(e.control_hz(new)):.2f} Hz control")
