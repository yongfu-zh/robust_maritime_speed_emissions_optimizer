# Limitations

This is a research prototype, not an onboard control, navigation, regulatory, or safety-critical system.

- Synthetic data cannot reproduce the hydrodynamics of a specific hull or propulsion plant.
- The model omits engine transients, propeller effects, trim optimization, machinery degradation, and high-frequency sensor dynamics.
- The optimizer selects discrete speeds and does not perform geographic weather routing, collision avoidance, or traffic-separation compliance.
- Emissions use a configurable fuel-to-CO2 conversion factor and are not a regulatory compliance calculation.

## Future work
- validate on authorized vessel telemetry or suitable public datasets;
- add vessel-specific resistance and propulsion features;
- add probabilistic/conformal uncertainty intervals;
- include trim and draft optimization;
- integrate geographic weather routing;
- support online adaptation to hull/engine condition drift;
- optimize schedule reliability and emissions jointly;
- compare with additional naval-architecture baselines.
