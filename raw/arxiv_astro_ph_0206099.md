---
source_url: https://arxiv.org/abs/astro-ph/0206099
captured_at: 2026-05-24
author: G. Kovács, S. Zucker, T. Mazeh
contributor: Michael Fryer
---

# A box-fitting algorithm in the search for periodic transits

**Authors:** G. Kovács, S. Zucker, T. Mazeh  
**Published:** 2002-06-06  
**arXiv:** astro-ph/0206099  
**Journal:** A&A 391, 369-377 (2002)

## Abstract

We study the statistical characteristics of a box-fitting algorithm to analyze stellar photometric time series in the search for periodic transits by extrasolar planets. The algorithm searches for signals characterized by a periodic alternation between two discrete levels, with much less time spent at the lower level. We present numerical as well as analytical results to predict the possible detection significance at various signal parameters. It is shown that the crucial parameter is the effective signal-to-noise ratio -- the expected depth of the transit divided by the standard deviation of the measured photometric average within the transit. When this parameter exceeds the value of 6 we can expect a significant detection of the transit. We show that the box-fitting algorithm performs better than other methods available in the astronomical literature, especially for low signal-to-noise ratios.

## Key Concepts

### Box Least Squares (BLS) Algorithm

The BLS algorithm detects periodic transit signals in stellar photometric time series by fitting a box-shaped model to the light curve. The model assumes the flux alternates between two discrete levels: the out-of-transit baseline and the in-transit depth. Unlike sinusoidal periodogram methods (e.g., Lomb-Scargle), BLS is specifically designed for the asymmetric duty cycle of planetary transits, where the transit duration is much shorter than the orbital period.

**Algorithm steps:**
1. Phase-fold the light curve at a trial period
2. For each phase and duration, compute the weighted average in-transit and out-of-transit flux
3. Maximize the Signal Residue (SR) statistic over all trial (period, phase, duration) combinations
4. Peak in the BLS spectrum identifies the best-fit period, epoch, and duration

### Signal Residue (SR) Statistic

The SR statistic is the core detection metric:

```
SR = s^2 / (r * (1 - r))
```

where `s` is the weighted mean depth of the folded in-transit bins and `r` is the fractional transit duration. The SR is maximized by the box that best fits the periodic dip.

### Effective Signal-to-Noise Ratio (SNR_eff)

The critical detection parameter is:

```
SNR_eff = delta / sigma_transit
```

where `delta` is the transit depth and `sigma_transit` is the standard deviation of the photometric average within transit. Detection is reliable when `SNR_eff > 6`.

### Comparison to Other Methods

BLS outperforms:
- **Lomb-Scargle periodogram**: designed for sinusoidal signals, poor sensitivity to box-shaped transits
- **String-length methods**: less sensitive at low SNR
- **Template matching**: BLS is computationally equivalent but more flexible

BLS is particularly superior at low SNR, which is the regime relevant for Earth-sized planets and long-period transits.

## Relationship to Neural Network Classifiers

BLS is the standard first-stage detection algorithm in photometric planet search pipelines. Neural network classifiers (AstroNet, Astronet-Triage, Astronet-Triage-v2) operate downstream of BLS:

1. **BLS detection**: Identifies periodic dip candidates from raw light curves, producing a list of Threshold Crossing Events (TCEs)
2. **Neural classifier**: Scores each TCE as planet candidate vs. false positive

This division of labor is fundamental: BLS handles the combinatorial search over (period, epoch, duration) space; the neural network handles the morphological classification of the phased light curve.

In Tey et al. 2023 (Astronet-Triage-v2), BLS is run as part of the Quick-Look Pipeline (QLP) before the model scores TOI candidates.

## Key Results

- Box-fitting SNR_eff > 6 threshold provides reliable detection across tested parameters
- BLS performs better than Lomb-Scargle and string-length methods, especially at low SNR
- Analytical formulas derived for detection probability as function of transit depth, duration, and number of data points
- Algorithm validated on synthetic light curves and demonstrated on real photometric data

## Applications in Modern Surveys

- **Kepler**: BLS applied to all light curves before AstroNet classification (Shallue & Vanderburg 2018)
- **TESS**: QLP runs BLS on 2-minute cadence data, outputs TCEs that Astronet-Triage scores (Yu et al. 2019, Tey et al. 2023)
- **K2**: Same pipeline architecture
- **PLATO** (future): BLS or BLS-derived methods expected as first-stage detection

## Citation Context

Cited by virtually all neural network exoplanet classifiers as the standard detection front-end:
- Shallue & Vanderburg 2018 (arXiv:1712.05044) - AstroNet, Kepler
- Ansdell et al. 2018 (arXiv:1810.13434) - stellar parameter extension
- Yu et al. 2019 (arXiv:1904.02726) - Astronet-Triage, TESS
- Tey et al. 2023 (arXiv:2301.01371) - Astronet-Triage-v2, QLP deployment

## References

- Lomb 1976, Scargle 1982 (Lomb-Scargle periodogram)
- Lafler & Kinman 1965 (string-length method)
- Defay et al. 2001 (matched filter for transits)
