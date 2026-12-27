# Industrial case. A vibration alarm that loses a moving spectral line

A vibration alarm detects a repeating component at 32 Hz on a test stand. On a second machine the same type of event passes almost unnoticed. Is the feature absent, or has it moved? The question comes before the choice of classifier. The GIPSA-lab project in Kim Phuc Tran's research record used automatic spectral monitoring and statistical classification for wind-turbine fault detection during 2016–2017. This 2026 exercise poses a related question on synthetic rotating equipment. The speeds, amplitudes and class labels below are chosen for the exercise. [Research record, §1.1.3](https://lilloa.univ-lille.fr/bitstream/handle/20.500.12210/74884/HDR_TRAN_Kim-Phuc.pdf#page=21)

## Measurement and hypothesis

A single accelerometer records acceleration in units of gravitational acceleration, $g$, sampled at 256 Hz. A tachometer reports shaft revolutions per second. During a two-second window, treat the shaft speed $f_s$ as constant. A component with order $q$ cycles per revolution appears at temporal frequency $q f_s$. In this example a stronger component of order 3.2 defines the injected abnormal condition. It appears at 32 Hz for a 10 Hz shaft and at 41.6 Hz for a 13 Hz shaft. A detected line alone cannot identify its mechanical cause.

![A synthetic order-3.2 line moves out of the shaded fixed band as shaft speed increases.](../figures/speed-dependent-spectrum.png)

*Two individual abnormal windows. The shaded interval remains at 32 Hz. The dashed marker follows the measured speed. Only the frequency interval containing the candidate feature is shown.*

Let $x_n$ be an acceleration sample, $w_n$ the Hann window and $N=512$ the number of samples. Subtract the window's unweighted sample mean $\bar x$, then compute the unnormalised discrete Fourier transform $X_k$ of $w_n(x_n-\bar x)$. For the interior bins of the one-sided spectrum, use

$$
P_k=\frac{2|X_k|^2}{N\sum_n w_n^2}.
$$

Use a factor of one at DC and Nyquist. Each $P_k$ has units of $g^2$ and contributes to the window-normalised mean square. Frequency bins are 0.5 Hz apart. A finite record spreads the energy of an off-bin sinusoid into neighbouring bins, which motivates summing bins around the expected line. This operation is a narrowband measurement. Its magnitude still depends on sensor mounting, local noise and the width of the band.

## Two features, one experiment

The fixed feature sums $P_k$ over $32\pm1.25$ Hz. The speed-dependent feature uses $3.2 f_s\pm1.25$ Hz. Width, order and reference speed are fixed before observing the test windows. The rule flags a window if its feature exceeds that feature's empirical 95th percentile on 240 healthy calibration windows from 12 machines operating near 10 Hz. Twelve different machines supply the evaluation windows. Each contributes eight healthy and eight abnormal windows to each speed regime. The two features see exactly the same signals.

| Evaluation speed | Feature | False alarms / healthy windows | Detected / abnormal windows |
|---|---|---:|---:|
| Near nominal (9.8–10.2 Hz) | Fixed band | 5 / 96 | 96 / 96 |
| Near nominal | Speed-dependent band | 6 / 96 | 96 / 96 |
| Higher speed (12.0–13.5 Hz) | Fixed band | 0 / 96 | 0 / 96 |
| Higher speed | Speed-dependent band | 6 / 96 | 96 / 96 |

The apparent improvement in fixed-band false alarms at higher speed conceals a complete loss of sensitivity. Holding the physical hypothesis constant moved the feature in hertz. The generator deliberately makes the order known and the two signal amplitudes well separated. A field instrument may exhibit variable gains, load-dependent amplitudes, speed changes within a window or overlapping harmonics. The 96 windows share 12 machines. Confidence calculations that treat all 96 as independent would overstate the number of independent assets.

Run `python labs/07_vibration_orders.py` from the repository root. Read the functions for the signal, the spectrum and the band integral before changing a parameter. Record the test result above as the outcome of the frozen comparison. Further tuning on these windows turns them into development data.

## Diagnose the measurement before escalating the alarm

If the shaft frequency is unknown, the second feature is undefined. A useful interface records the raw window, the tachometer value and its quality flag, both band bounds, the reference threshold and the time of the observation. The operator can inspect the evidence and request another measurement. Estimate whether a remeasurement is affordable and whether it can resolve the ambiguity before recommending maintenance. In HCLM terms, a later decision needs an observable quantity, a protected outcome and a named decision authority. The calculation here supplies evidence for the diagnostic step.

## Questions with worked answers

1. **What is the effect of tachometer bias?** If the true shaft speed is 13 Hz but the instrument reports 12.5 Hz, the estimated centre is 40 Hz. Its 1.6 Hz separation from the true line exceeds the 1.25 Hz half-width. The line centre falls outside the band, although spectral leakage can leave some energy inside it. A speed bias exceeding $1.25/3.2\simeq0.39$ Hz can produce this geometry.
2. **Why keep whole machines apart?** A mounting gain or sensor response is shared across windows of one machine. A random split of windows evaluates familiar machines and can reward machine-specific features. A machine-held-out test answers the transfer question; a chronological split within one machine answers a different forecasting question.
3. **What is a sensible next experiment?** Freeze the two rules. Acquire complete speed sweeps from additional machines with logged speed quality, sensor mounting, load and independent maintenance confirmation. Report errors per machine and by operating condition. Count windows with missing speed separately, and include the cost of remeasurement for those windows. The operator's evidence for commissioning then includes coverage as well as sensitivity.
