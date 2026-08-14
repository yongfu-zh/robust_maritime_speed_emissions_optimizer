# Methodology

## Research hypothesis
A compact physics-inspired fuel model captures the dominant speed-power relationship but misses nonlinear weather, loading, fouling, and interaction effects. Residual machine learning can capture these remaining effects without discarding the interpretable baseline.

A second hypothesis is operational: if fuel use is estimated under multiple weather/current realizations, route-level speeds can be optimized for expected fuel while penalizing uncertainty and respecting an ETA constraint.

## Synthetic data
The generator creates segment-level vessel speed, draft, displacement ratio, wind, wave-height proxy, current, water temperature, fouling index, and fuel rate. The target contains cubic speed behavior plus nonlinear environmental and condition interactions and random noise.

## Baseline
`CubicSpeedBaseline` uses linear regression over speed cubed, draft, displacement ratio, wave height, headwind component, and current.

## Improved model
`HybridResidualFuelModel` fits the baseline first, computes residuals, and then learns those residuals with `HistGradientBoostingRegressor` using raw and engineered features. Final prediction equals baseline prediction plus learned correction.

## Robust optimization
Each route leg contains several synthetic weather/current scenarios. Candidate speeds are evaluated by expected fuel, upper-tail fuel risk, and travel time. A dynamic program minimizes expected fuel plus a risk penalty and a speed-smoothness penalty under a maximum voyage-time constraint.

## Evaluation
Prediction metrics are MAE, RMSE, R2, and MAPE. Route metrics include total fuel, estimated CO2 via a configurable factor, voyage time, fuel per nautical mile, and fuel reduction versus a fixed 15-knot reference policy. Random seeds are fixed and CSV/JSON/PNG outputs are saved.
