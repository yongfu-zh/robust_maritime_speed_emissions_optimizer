from pathlib import Path
import matplotlib.pyplot as plt

def plot_model_metrics(df,path):
    Path(path).parent.mkdir(parents=True,exist_ok=True)
    ax=df.set_index('model')[['MAE_kg_h','RMSE_kg_h']].plot(kind='bar',figsize=(7,4)); ax.set_ylabel('Error (kg/h)'); ax.set_title('Fuel-rate prediction error')
    plt.tight_layout(); plt.savefig(path,dpi=140); plt.close()

def plot_speed_plan(speeds,path):
    Path(path).parent.mkdir(parents=True,exist_ok=True); plt.figure(figsize=(7,4)); x=range(1,len(speeds)+1)
    plt.plot(x,speeds,marker='o'); plt.xlabel('Route leg'); plt.ylabel('Selected speed (kn)'); plt.title('Optimized leg-by-leg speed plan'); plt.xticks(list(x)); plt.tight_layout(); plt.savefig(path,dpi=140); plt.close()
