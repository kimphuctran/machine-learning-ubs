"""Inspect a speed-dependent vibration signature on synthetic, disjoint machines."""
import argparse
from pathlib import Path

import numpy as np

FS = 256  # samples per second
N = 512
ORDER = 3.2  # cycles per shaft revolution in this teaching model
NOMINAL_HZ = 10.0
HALF_WIDTH = 1.25  # Hz
FREQUENCY = np.fft.rfftfreq(N, 1 / FS)


def signal(rng, shaft_hz, abnormal, gain):
    """Simulate a window with nearly constant shaft speed and independent noise."""
    t = np.arange(N) / FS
    phases = rng.uniform(0, 2 * np.pi, 3)
    signature = rng.uniform(.23, .42) if abnormal else rng.uniform(.02, .08)
    lines = (np.sin(2 * np.pi * shaft_hz * t + phases[0])
             + .28 * np.sin(2 * np.pi * 2 * shaft_hz * t + phases[1])
             + signature * np.sin(2 * np.pi * ORDER * shaft_hz * t + phases[2]))
    return gain * lines + rng.normal(0, .35, N)


def bin_power(series):
    """One-sided mean-square contributions for a window of even length N."""
    window = np.hanning(N)
    weighted = window * (series - np.mean(series))
    power = np.abs(np.fft.rfft(weighted)) ** 2 / (N * (window @ window))
    power[1:-1] *= 2
    return power


def features(power, measured_hz):
    centres = (ORDER * NOMINAL_HZ, ORDER * measured_hz)
    return [power[np.abs(FREQUENCY - centre) <= HALF_WIDTH].sum() for centre in centres]


def calibration_scores(rng):
    scores = []
    for _ in range(12):
        gain = rng.uniform(.85, 1.15)
        for _ in range(20):
            shaft = rng.uniform(9.8, 10.2)
            power = bin_power(signal(rng, shaft, False, gain))
            scores.append(features(power, shaft))
    return np.array(scores)


def evaluate(rng, thresholds):
    # The same 12 new machines contribute paired windows to both operating regimes.
    counts = np.zeros((2, 2, 2), dtype=int)  # regime, feature, healthy/abnormal
    denominator = np.zeros((2, 2), dtype=int)
    for _ in range(12):
        gain = rng.uniform(.85, 1.15)
        for regime, limits in enumerate(((9.8, 10.2), (12.0, 13.5))):
            for abnormal in (False, True):
                for _ in range(8):
                    shaft = rng.uniform(*limits)
                    power = bin_power(signal(rng, shaft, abnormal, gain))
                    counts[regime, :, int(abnormal)] += np.asarray(features(power, shaft)) > thresholds
                    denominator[regime, int(abnormal)] += 1
    return counts, denominator


def plot(path):
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.8), sharey=True, layout="constrained")
    rng = np.random.default_rng(42)
    for ax, speed in zip(axes, (10., 13.)):
        spectrum = bin_power(signal(rng, speed, True, 1.))
        ax.axvspan(ORDER * NOMINAL_HZ - HALF_WIDTH, ORDER * NOMINAL_HZ + HALF_WIDTH,
                   color="#bd6225", alpha=.22, label="Fixed band")
        ax.axvline(ORDER * speed, color="#087d78", linestyle="--", label="Order 3.2")
        ax.plot(FREQUENCY, spectrum, color="#203549", lw=1.1)
        ax.set(xlim=(26, 48), ylim=(0, .050), title=f"Shaft speed {speed:g} Hz",
               xlabel="Frequency (Hz)")
        ax.spines[['top', 'right']].set_visible(False)
    axes[0].set_ylabel("Mean square per bin (g²)")
    axes[0].legend(frameon=False, loc="upper right", fontsize=8)
    fig.savefig(path, dpi=185)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figure", type=Path, help="Save an optional illustration (requires Matplotlib)")
    args = parser.parse_args()
    rng = np.random.default_rng(29)
    thresholds = np.quantile(calibration_scores(rng), .95, axis=0)
    print("Healthy calibration thresholds (g²):", np.round(thresholds, 5))
    counts, totals = evaluate(rng, thresholds)
    for k, regime in enumerate(("Near nominal", "Higher speed")):
        for j, feature in enumerate(("Fixed Hz", "Order-based")):
            fp, tp = counts[k, j]
            healthy, abnormal = totals[k]
            print(f"{regime:13s} {feature:11s} false alarms {fp}/{healthy}, detected {tp}/{abnormal}")
    if args.figure:
        plot(args.figure)


if __name__ == "__main__":
    main()
