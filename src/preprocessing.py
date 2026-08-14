"""Preprocessing and physics-motivated feature engineering."""
import numpy as np
from sklearn.model_selection import train_test_split

def engineer_features(df):
    out=df.copy()
    out['headwind_component_ms']=out.wind_speed_ms*np.cos(np.deg2rad(out.wind_angle_deg))
    out['speed_cubed']=out.speed_kn**3
    out['wave_speed_interaction']=out.wave_height_m*out.speed_kn
    out['fouling_speed_sq']=out.fouling_index*out.speed_kn**2
    out['adverse_current_kn']=np.maximum(-out.current_kn,0)
    return out

def split_dataset(df, random_state=42):
    X=df.drop(columns=['fuel_rate_kg_h']); y=df.fuel_rate_kg_h
    return train_test_split(X,y,test_size=.25,random_state=random_state)
