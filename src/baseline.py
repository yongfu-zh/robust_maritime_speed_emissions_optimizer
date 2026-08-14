"""Interpretable cubic-speed baseline."""
import numpy as np, pandas as pd
from sklearn.linear_model import LinearRegression

class CubicSpeedBaseline:
    def __init__(self): self.model=LinearRegression()
    @staticmethod
    def _x(X):
        return pd.DataFrame({'speed_cubed':X.speed_kn**3,'draft_m':X.draft_m,
          'displacement_ratio':X.displacement_ratio,'wave_height_m':X.wave_height_m,
          'headwind_component_ms':X.wind_speed_ms*np.cos(np.deg2rad(X.wind_angle_deg)),
          'current_kn':X.current_kn},index=X.index)
    def fit(self,X,y): self.model.fit(self._x(X),y); return self
    def predict(self,X): return self.model.predict(self._x(X))
