"""Evaluation metrics."""
import numpy as np
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score

def regression_metrics(y,p):
    y=np.asarray(y); p=np.asarray(p)
    return {'MAE_kg_h':float(mean_absolute_error(y,p)),'RMSE_kg_h':float(np.sqrt(mean_squared_error(y,p))),
            'R2':float(r2_score(y,p)),'MAPE_pct':float(np.mean(np.abs((y-p)/y))*100)}

def route_metrics(fuel_kg,hours,distance_nm,co2_factor_kg_per_kg_fuel=3.114):
    return {'total_fuel_kg':float(fuel_kg),'total_time_h':float(hours),'distance_nm':float(distance_nm),
            'fuel_per_nm_kg':float(fuel_kg/distance_nm),'estimated_co2_kg':float(fuel_kg*co2_factor_kg_per_kg_fuel)}
