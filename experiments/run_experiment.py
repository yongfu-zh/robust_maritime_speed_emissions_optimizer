from pathlib import Path
import sys,json,pandas as pd
ROOT=Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path: sys.path.insert(0,str(ROOT))
from src.data_generator import generate_voyage_segments,generate_route_scenarios
from src.preprocessing import split_dataset
from src.baseline import CubicSpeedBaseline
from src.model import HybridResidualFuelModel
from src.evaluation import regression_metrics,route_metrics
from src.optimizer import optimize_route_speeds,evaluate_fixed_speed
from src.visualization import plot_model_metrics,plot_speed_plan

def main():
    out=ROOT/'outputs'; out.mkdir(exist_ok=True)
    df=generate_voyage_segments(5000,42); Xtr,Xte,ytr,yte=split_dataset(df,42)
    baseline=CubicSpeedBaseline().fit(Xtr,ytr); hybrid=HybridResidualFuelModel(42).fit(Xtr,ytr)
    rows=[]
    for name,m in [('cubic_physics_baseline',baseline),('hybrid_residual_model',hybrid)]: rows.append({'model':name,**regression_metrics(yte,m.predict(Xte))})
    md=pd.DataFrame(rows); md.to_csv(out/'model_metrics.csv',index=False); plot_model_metrics(md,out/'model_metrics.png')
    sc=generate_route_scenarios(10,24,123); fixed=evaluate_fixed_speed(hybrid,sc,15.0); eta=fixed['expected_time_h']
    opt=optimize_route_speeds(hybrid,sc,max_total_hours=eta)
    dist=float(sc.groupby('leg_id').distance_nm.first().sum()); fs=route_metrics(fixed['expected_fuel_kg'],fixed['expected_time_h'],dist); os=route_metrics(opt['expected_fuel_kg'],opt['expected_time_h'],dist)
    comp={'fixed_15kn':fs,'optimized':os,'fuel_reduction_pct_vs_fixed':100*(fs['total_fuel_kg']-os['total_fuel_kg'])/fs['total_fuel_kg'],'optimized_speeds_kn':opt['speeds_kn'],'eta_limit_h':eta}
    (out/'route_comparison.json').write_text(json.dumps(comp,indent=2),encoding='utf-8'); plot_speed_plan(opt['speeds_kn'],out/'optimized_speed_plan.png')
    print('\nMODEL COMPARISON'); print(md.to_string(index=False)); print('\nROUTE OPTIMIZATION'); print(json.dumps(comp,indent=2))
if __name__=='__main__': main()
