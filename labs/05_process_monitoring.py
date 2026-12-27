"""Finite-horizon evaluation of a log-ratio CUSUM on simulated production batches.

Run from the repository root: python labs/05_process_monitoring.py
Only NumPy is required. Each row of random draws represents a separate trajectory.
"""

from dataclasses import dataclass

import numpy as np


SEED = 2017
PATHS = 6000
HORIZON = 250
PROCESS_SD = 0.012        # standard deviation on the natural-log ratio scale
PROBE_SD = 0.006          # independent additive error on each log reading
OBSERVED_SD = np.sqrt(PROCESS_SD**2 + 2 * PROBE_SD**2)
REFERENCE_VALUE = 0.5    # CUSUM allowance in standardised observation units


@dataclass(frozen=True)
class Scenario:
    name: str
    limit: float
    scale: float = OBSERVED_SD
    process_shift: float = 0.0
    numerator_bias: float = 0.0


def first_signal(log_ratio_deviations, scenario):
    """Return the stopping time, or H+1 when no signal was observed by H."""
    horizon, paths = log_ratio_deviations.shape
    signal = np.full(paths, horizon + 1, dtype=int)
    statistic = np.zeros(paths)
    offset = scenario.process_shift + scenario.numerator_bias
    for t, deviations in enumerate(log_ratio_deviations, start=1):
        standardised = (deviations + offset) / scenario.scale
        statistic = np.maximum(0.0, statistic + standardised - REFERENCE_VALUE)
        newly_signalled = (signal > horizon) & (statistic >= scenario.limit)
        signal[newly_signalled] = t
    return signal


def wilson_interval(fraction, sample_size):
    """Two-sided 95% Wilson interval for independent Monte Carlo paths."""
    z = 1.959963984540054
    adjustment = z**2 / sample_size
    centre = (fraction + adjustment / 2) / (1 + adjustment)
    half_width = z * np.sqrt((fraction * (1 - fraction) + adjustment / 4) / sample_size) / (1 + adjustment)
    return max(0.0, centre - half_width), min(1.0, centre + half_width)


def main():
    rng = np.random.default_rng(SEED)
    shape = (HORIZON, PATHS)
    # The log-ratio deviation is U + e_A - e_B. The nominal ratio is two.
    deviations = rng.normal(0.0, PROCESS_SD, shape)
    deviations += rng.normal(0.0, PROBE_SD, shape)
    deviations -= rng.normal(0.0, PROBE_SD, shape)

    scenarios = [
        Scenario("In control, h=4", 4.0),
        Scenario("In control, h=5", 5.0),
        Scenario("In control, probe noise omitted", 5.0, scale=PROCESS_SD),
        Scenario("Process shift from batch 1", 5.0, process_shift=OBSERVED_SD),
        Scenario("Probe bias from batch 1", 5.0, numerator_bias=OBSERVED_SD),
    ]
    print(f"Seed={SEED}, paths={PATHS}, horizon={HORIZON}, observed SD={OBSERVED_SD:.6f}")
    print(f"{'Scenario':34s}  P(T<=25)   P(T<=H)    95% CI for P(T<=H)  censored  E[min(T,H)]")
    for scenario in scenarios:
        signals = first_signal(deviations, scenario)
        by_horizon = np.mean(signals <= HORIZON)
        lower, upper = wilson_interval(by_horizon, PATHS)
        censored = np.count_nonzero(signals > HORIZON)
        restricted_mean = np.minimum(signals, HORIZON).mean()
        print(f"{scenario.name:34s}  {np.mean(signals <= 25):8.3f}  "
              f"{by_horizon:8.3f}    [{lower:.4f}, {upper:.4f}]  {censored:8d}  {restricted_mean:11.2f}")


if __name__ == "__main__":
    main()
