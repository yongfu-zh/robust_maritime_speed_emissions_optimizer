"""Scenario-based robust leg-speed optimization."""
import numpy as np

def _leg_fuels(model,df,speed):
    x=df.drop(columns=['leg_id','scenario_id','distance_nm']).copy(); x['speed_kn']=speed
    rate=np.clip(model.predict(x),1,None); d=float(df.distance_nm.iloc[0])
    t=d/np.clip(speed+df.current_kn.to_numpy(),3,None)
    return rate*t

def evaluate_fixed_speed(model,scenarios,speed_kn):
    fuel=time=0.0
    for leg in sorted(scenarios.leg_id.unique()):
        df=scenarios[scenarios.leg_id==leg]; d=float(df.distance_nm.iloc[0])
        fuel+=float(np.mean(_leg_fuels(model,df,speed_kn)))
        time+=float(np.mean(d/np.clip(speed_kn+df.current_kn.to_numpy(),3,None)))
    return {'speed_kn':float(speed_kn),'expected_fuel_kg':fuel,'expected_time_h':time}

def optimize_route_speeds(model,scenarios,speed_grid=(11,12,13,14,15,16,17,18),max_total_hours=None,risk_weight=.35,smoothness_weight=4.0):
    legs=sorted(scenarios.leg_id.unique()); grid=tuple(map(float,speed_grid)); stats={}
    for leg in legs:
        df=scenarios[scenarios.leg_id==leg]; d=float(df.distance_nm.iloc[0])
        for s in grid:
            fuels=_leg_fuels(model,df,s); ef=float(np.mean(fuels)); q=float(np.quantile(fuels,.9))
            et=float(np.mean(d/np.clip(s+df.current_kn.to_numpy(),3,None)))
            stats[(leg,s)]=(ef,max(q-ef,0),et)
    if max_total_hours is None:
        max_total_hours=sum(stats[(l,max(grid))][2] for l in legs)*1.45
    bin_min=1; max_bins=int(np.ceil(max_total_hours*60/bin_min))+len(legs); states={}
    first=legs[0]
    for s in grid:
        f,r,t=stats[(first,s)]; b=int(np.ceil(t*60/bin_min))
        if b<=max_bins: states[(b,s)]=(f+risk_weight*r,[s],f,t)
    for leg in legs[1:]:
        ns={}
        for (used,prev),(obj,path,tf,tt) in states.items():
            for s in grid:
                f,r,t=stats[(leg,s)]; nb=used+int(np.ceil(t*60/bin_min))
                if nb>max_bins: continue
                no=obj+f+risk_weight*r+smoothness_weight*(s-prev)**2
                key=(nb,s); val=(no,path+[s],tf+f,tt+t)
                if key not in ns or no<ns[key][0]: ns[key]=val
        states=ns
    feasible=[v for v in states.values() if v[3] <= max_total_hours + 1e-9]
    if not feasible: raise ValueError('No feasible speed plan satisfies ETA constraint')
    obj,path,f,t=min(feasible,key=lambda z:z[0])
    return {'speeds_kn':path,'objective':float(obj),'expected_fuel_kg':float(f),'expected_time_h':float(t),'max_total_hours':float(max_total_hours)}
