"""Synthetic data for vessel fuel prediction and route optimization."""
import numpy as np
import pandas as pd

def generate_voyage_segments(n_samples=5000, random_state=42):
    rng=np.random.default_rng(random_state)
    speed=rng.uniform(8,20,n_samples); draft=rng.uniform(7.5,12.5,n_samples)
    disp=rng.uniform(.65,1.05,n_samples); wind=np.clip(rng.normal(7,3,n_samples),0,18)
    angle=rng.uniform(0,180,n_samples); wave=np.clip(rng.gamma(2,.65,n_samples),.1,5)
    current=rng.uniform(-1.5,1.5,n_samples); temp=rng.uniform(2,30,n_samples); foul=rng.uniform(0,1,n_samples)
    tws=np.clip(speed-.7*current,5,None); head=np.cos(np.deg2rad(angle))
    fuel=(135+.90*tws**3+55*disp+3.2*(draft-9.5)**2+
          .75*wind**2*np.maximum(head,-.15)+13*wave**1.7*(tws/14)**1.2+
          45*foul*(tws/14)**2+.10*(temp-16)**2+4*wave*wind+
          18*foul*disp+.15*wind*tws**1.4+rng.normal(0,18,n_samples))
    return pd.DataFrame({'speed_kn':speed,'draft_m':draft,'displacement_ratio':disp,
      'wind_speed_ms':wind,'wind_angle_deg':angle,'wave_height_m':wave,'current_kn':current,
      'water_temp_c':temp,'fouling_index':foul,'fuel_rate_kg_h':np.clip(fuel,80,None)})

def generate_route_scenarios(n_legs=10, scenarios_per_leg=20, random_state=123):
    rng=np.random.default_rng(random_state); rows=[]
    for leg in range(n_legs):
        d=rng.uniform(28,55); bw=rng.uniform(.7,2.4); bwi=rng.uniform(4,12); bc=rng.uniform(-.8,.8)
        draft=rng.uniform(8.5,11.5); disp=rng.uniform(.78,1.02); foul=rng.uniform(.15,.65)
        for s in range(scenarios_per_leg):
            rows.append({'leg_id':leg,'scenario_id':s,'distance_nm':d,'draft_m':draft,
              'displacement_ratio':disp,'wind_speed_ms':max(0,rng.normal(bwi,1.7)),
              'wind_angle_deg':rng.uniform(15,165),'wave_height_m':max(.1,rng.normal(bw,.4)),
              'current_kn':rng.normal(bc,.3),'water_temp_c':rng.uniform(8,26),'fouling_index':foul})
    return pd.DataFrame(rows)
