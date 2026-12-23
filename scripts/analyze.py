import argparse,json
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def save(output):
    plt.tight_layout(); plt.savefig(output/"analysis.png",dpi=150); plt.close()
def analyze(d):
    n='Number of Births'; w='Average Birth Weight (g)'; a='Average Age of Mother (years)'
    d=d.copy()
    for c in (n,w,a): d[c]=pd.to_numeric(d[c],errors='coerce')
    if d[n].isna().any() or (d[n]<0).any(): raise ValueError('invalid birth counts')
    keys=['State Abbreviation','Year','Gender','Education Level Code']
    if d[keys].duplicated().any(): raise ValueError('duplicate group')
    def weighted(g,c):
        valid=g[c].notna()
        den=g.loc[valid,n].sum()
        return round(float((g.loc[valid,c]*g.loc[valid,n]).sum()/den),2) if den else None
    return {'aggregate_rows':len(d),'years':{str(y):{'reported_births':int(g[n].sum()),'weighted_avg_age':weighted(g,a),'weighted_avg_weight_g':weighted(g,w)} for y,g in d.groupby('Year')},'states_or_areas':int(d['State Abbreviation'].nunique())}
def plot(s,output):
    pd.Series({y:v['reported_births'] for y,v in s['years'].items()}).plot.bar(color='#287b8e',title='Reported births by year')
    plt.ylabel('Reported births'); plt.xticks(rotation=0); save(output)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--input",default="data/us births 2016-2021.csv");p.add_argument("--output",default="outputs");a=p.parse_args()
    out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
    result=analyze(pd.read_csv(a.input))
    (out/"summary.json").write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding="utf-8")
    plot(result,out)
    print(json.dumps(result,indent=2))
