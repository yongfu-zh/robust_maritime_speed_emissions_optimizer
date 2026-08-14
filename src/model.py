"""Hybrid physics-guided residual learning model."""
import numpy as np
from sklearn.ensemble import HistGradientBoostingRegressor
from src.baseline import CubicSpeedBaseline
from src.preprocessing import engineer_features

class HybridResidualFuelModel:
    def __init__(self, random_state=42):
        self.physics=CubicSpeedBaseline()
        self.residual=HistGradientBoostingRegressor(max_iter=180,learning_rate=.06,max_leaf_nodes=24,l2_regularization=.5,random_state=random_state)
        self.columns=None
    def fit(self,X,y):
        self.physics.fit(X,y); r=np.asarray(y)-self.physics.predict(X); xe=engineer_features(X)
        self.columns=list(xe.columns); self.residual.fit(xe[self.columns],r); return self
    def predict(self,X):
        xe=engineer_features(X)
        return self.physics.predict(X)+self.residual.predict(xe[self.columns])
