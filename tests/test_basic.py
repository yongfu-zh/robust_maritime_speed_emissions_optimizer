import numpy as np
from src.data_generator import generate_voyage_segments,generate_route_scenarios
from src.preprocessing import split_dataset
from src.model import HybridResidualFuelModel
from src.optimizer import evaluate_fixed_speed,optimize_route_speeds

def test_generator_reproducible():
    a=generate_voyage_segments(20,7); b=generate_voyage_segments(20,7); assert a.equals(b); assert np.all(a.fuel_rate_kg_h>0)

def test_model_predicts():
    d=generate_voyage_segments(300,8); Xtr,Xte,ytr,_=split_dataset(d,8); m=HybridResidualFuelModel(8).fit(Xtr,ytr); assert len(m.predict(Xte))==len(Xte)

def test_optimizer_feasible():
    d=generate_voyage_segments(500,9); Xtr,_,ytr,_=split_dataset(d,9); m=HybridResidualFuelModel(9).fit(Xtr,ytr); s=generate_route_scenarios(4,6,9); f=evaluate_fixed_speed(m,s,15)
    r=optimize_route_speeds(m,s,speed_grid=(12,14,16,18),max_total_hours=f['expected_time_h']*1.05); assert len(r['speeds_kn'])==4
