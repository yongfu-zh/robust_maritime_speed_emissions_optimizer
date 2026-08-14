# Robust Maritime Speed & Emissions Optimizer

A reproducible research prototype for **physics-guided fuel prediction and uncertainty-aware vessel speed optimization**.

## Project overview
This project asks one focused research question: **Can an interpretable physics-inspired fuel model be improved with nonlinear residual learning, and can that improved model support robust route-level speed decisions under uncertain wind, waves, and currents?**

The repository intentionally avoids becoming a broad shipping platform. It is a compact research implementation with a baseline, an improved method, quantitative evaluation, a constrained optimization layer, tests, documentation, and reproducible outputs.

## Research problem
Ship fuel use is highly sensitive to speed and is also affected by loading, weather, currents, hull condition, and nonlinear interactions. Pure first-order models can miss these effects, while pure black-box models can obscure the dominant engineering relationship.

This prototype evaluates three connected components:

1. **Baseline:** interpretable cubic-speed fuel model.
2. **Improved method:** physics-guided residual learning with gradient boosting.
3. **Decision layer:** scenario-based dynamic programming for leg-by-leg speed selection under an ETA constraint.

The optimization objective balances expected fuel consumption, upper-tail uncertainty, and speed smoothness.

## Why the topic matters
Maritime transportation supports ports, supply chains, logistics, trade, and economic activity. Improving vessel energy efficiency can reduce fuel demand and associated emissions while preserving schedule constraints. This makes fuel-aware speed planning a technically meaningful problem for cleaner and more efficient transportation systems.

## Repository structure
```text
robust_maritime_speed_emissions_optimizer/
├── README.md
├── requirements.txt
├── LICENSE
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── data_generator.py
│   ├── preprocessing.py
│   ├── baseline.py
│   ├── model.py
│   ├── evaluation.py
│   ├── optimizer.py
│   └── visualization.py
├── experiments/
│   ├── __init__.py
│   └── run_experiment.py
├── docs/
│   ├── methodology.md
│   ├── limitations.md
│   └── research_positioning.md
└── tests/
    └── test_basic.py
```

## Installation
Python 3.10+ recommended.
```bash
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
# .venv\\Scripts\\Activate.ps1  # Windows PowerShell
pip install -r requirements.txt
```

## Quick start
From the repository root:
```bash
python experiments/run_experiment.py
pytest -q
```
The experiment is designed to finish within a few minutes on a normal laptop.

## Methodology summary
The synthetic dataset includes speed, draft, displacement, wind, wave-height proxy, current, water temperature, fouling index, and fuel rate. The baseline is a cubic-speed engineering regression. The improved method fits that baseline and learns only its residual error using histogram gradient boosting. For route optimization, several weather/current scenarios are generated per leg and candidate speeds are evaluated with a dynamic program under a voyage-time constraint.

Conceptually:
```text
fuel prediction = interpretable physics trend + learned nonlinear correction

route objective = expected fuel + uncertainty penalty + speed-change penalty
```

## Evaluation metrics
Prediction: MAE, RMSE, R2, MAPE.

Operational: expected fuel, estimated CO2, total voyage time, fuel per nautical mile, and fuel reduction versus a fixed 15-knot reference policy.

## Example output
Running the experiment creates:
```text
outputs/
├── model_metrics.csv
├── model_metrics.png
├── optimized_speed_plan.png
└── route_comparison.json
```
The terminal prints the baseline-versus-hybrid model comparison and the optimized route summary.

## Reproducibility
Random seeds are fixed for data generation, train/test splitting, gradient boosting, and route/weather scenarios. All source code required to regenerate the experiment is included.

## Limitations
The project uses synthetic data and simplified physics. It is not a navigation, engine-control, emissions-compliance, or safety-critical system. Vessel-specific calibration, engineering validation, and operational safeguards would be required before real use. See `docs/limitations.md`.

## Future work
- validation on authorized real vessel telemetry or suitable public datasets;
- vessel-specific hydrodynamic calibration;
- probabilistic uncertainty intervals;
- trim/draft optimization;
- geographic weather routing;
- online adaptation to hull and engine degradation;
- schedule-reliability and multi-objective optimization;
- comparison with stronger naval-architecture baselines.

## Research positioning
See `docs/research_positioning.md` for how the prototype relates to maritime energy efficiency, intelligent transportation, technical implementation capability, and potential real-world impact.

## Disclaimer
This repository is a **research prototype** for reproducible technical experimentation. It does not claim commercial deployment, regulatory approval, real-world emissions reductions, company adoption, or operational validation.
