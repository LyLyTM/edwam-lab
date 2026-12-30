"""Exact-arithmetic audit of the ED-WAM abstract (arXiv:2612.46225).

Only numbers printed in the abstract are used: 1.7x (LIBERO) and 3.5x
(RoboTwin 2.0) mean whole-policy speedups vs Fast-WAM, "without reducing
average success rates". No absolute latency, success rate, task/episode
count, step budget, or hardware is printed.
"""
from fractions import Fraction

LIBERO = Fraction(17, 10)
ROBOTWIN = Fraction(35, 10)


def time_remaining(speedup: Fraction) -> Fraction:
    return Fraction(1, 1) / speedup


def time_saved(speedup: Fraction) -> Fraction:
    return 1 - time_remaining(speedup)


def benchmark_ratio() -> Fraction:
    return ROBOTWIN / LIBERO


def rounding_interval(speedup: Fraction) -> tuple[Fraction, Fraction]:
    """One-decimal rounding: [s-0.05, s+0.05)."""
    return speedup - Fraction(1, 20), speedup + Fraction(1, 20)


def amdahl_min_denoising_fraction(speedup: Fraction) -> Fraction:
    """Whole-policy speedup S needs denoising share f >= 1 - 1/S,
    even if denoising itself were made infinitely fast."""
    return 1 - Fraction(1, 1) / speedup


def required_denoising_cut(speedup: Fraction, f: Fraction) -> Fraction:
    """Fraction of denoising time that must be removed, given denoising
    is share f of whole-policy time: 1/S = (1-f) + f*(1-cut)."""
    return 1 - (Fraction(1, 1) / speedup - (1 - f)) / f


def executed_step_fraction(speedup: Fraction, f: Fraction = Fraction(1)) -> Fraction:
    """If per-step cost is constant, executed steps / original steps."""
    return 1 - required_denoising_cut(speedup, f)


def mean_of_ratios(pairs: list[tuple[Fraction, Fraction]]) -> Fraction:
    return sum(b / a for a, b in pairs) / len(pairs)


def ratio_of_means(pairs: list[tuple[Fraction, Fraction]]) -> Fraction:
    return (sum(b for a, b in pairs) / len(pairs)) / (sum(a for a, b in pairs) / len(pairs))


def toy_mean_ambiguity() -> tuple[Fraction, Fraction]:
    """(new, old) times: one long task barely faster, one short task 3.4x.
    Mean of ratios = 2.2x while ratio of means is far lower."""
    pairs = [(Fraction(50), Fraction(100)), (Fraction(10), Fraction(34))]
    return mean_of_ratios(pairs), ratio_of_means(pairs)


def toy_average_success_hides_drops(n_tasks: int = 10, delta_pp: Fraction = Fraction(4)):
    """Half the tasks gain delta, half lose delta: average unchanged."""
    deltas = [delta_pp] * (n_tasks // 2) + [-delta_pp] * (n_tasks - n_tasks // 2)
    return sum(deltas) / n_tasks, min(deltas), max(deltas)


def detectable_diff_pp(n_episodes: int) -> float:
    """Rough 95% half-width (pp) for a success-rate difference at p=0.5,
    two independent groups of n episodes each."""
    import math
    return 100 * 1.96 * math.sqrt(2 * 0.25 / n_episodes)


def prefix_ceiling(prefix_fraction: Fraction) -> Fraction:
    """Retaining the schedule prefix caps speedup at 1/prefix if the
    suffix were free and everything else is denoising."""
    return Fraction(1, 1) / prefix_fraction


def control_hz(latency_ms: Fraction) -> Fraction:
    return Fraction(1000, 1) / latency_ms
