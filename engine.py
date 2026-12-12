import numpy as np, pandas as pd, json
from pathlib import Path
from scipy.spatial.distance import cdist
ROOT=Path(__file__).parent / "data"
grid=pd.read_csv(ROOT / "baku_grid.csv")
meta=json.loads((ROOT / "metadata.json").read_text())
pop=grid.population.to_numpy(); x=grid.x.to_numpy(); y=grid.y.to_numpy(); N=20
x0,y0,x1,y1=meta["bbox"]
coords=np.column_stack(((grid.lon-x0)*111.32*np.cos(np.deg2rad(40.425)),(grid.lat-y0)*111.32))
D=cdist(coords,coords)
occupied=np.flatnonzero(pop>0)
AGENTS=20; ROUNDS=4; CAP=10.; TRAVEL=12.
def scenario(seed):
    rng=np.random.default_rng(seed)
    center=rng.choice(occupied,p=pop[occupied]/pop.sum())
    intensity=.1+.9*np.exp(-D[center]**2/(2*4**2))
    demand=pop*intensity; demand=demand/demand.sum()*1000
    starts=rng.choice(occupied,AGENTS,replace=True,p=pop[occupied]/pop.sum())
    return demand,starts

def simulate(demand,starts,weights,seed=0,random=False):
    rng=np.random.default_rng(seed); remaining=demand.copy(); pos=starts.copy(); budget=np.full(AGENTS,TRAVEL); traveled=0.; visits=np.zeros(len(pop)); trace=[]
    for t in range(ROUNDS):
        assigned=np.zeros(len(pop))
        for j in range(AGENTS):
            dist=D[pos[j]]; feasible=(remaining>1e-9)&(dist<=budget[j]+1e-9)
            if not feasible.any(): continue
            underserved=np.divide(remaining,demand,out=np.zeros_like(demand),where=demand>0)
            score=weights[0]*remaining/max(remaining.max(),1e-9)-weights[1]*dist/TRAVEL-weights[2]*np.minimum(assigned,1)+weights[3]*underserved
            if random: score=rng.random(len(pop))
            k=int(np.argmax(np.where(feasible,score,-np.inf)))
            amount=min(CAP,remaining[k]); remaining[k]-=amount; budget[j]-=dist[k]; traveled+=dist[k]; pos[j]=k; assigned[k]+=1; visits[k]+=1
            trace.append((t,j,k,amount,float(dist[k])))
    served=demand-remaining
    assert np.all(remaining>=-1e-8) and served.sum()<=AGENTS*ROUNDS*CAP+1e-8 and np.all(budget>=-1e-8)
    # Four geographical quadrants; fairness is worst quadrant coverage.
    q=(x>=N/2).astype(int)+2*(y>=N/2).astype(int)
    totals=np.bincount(q,weights=demand,minlength=4); delivered=np.bincount(q,weights=served,minlength=4)
    rates=delivered[totals>0]/totals[totals>0]
    return dict(coverage=100*served.sum()/demand.sum(),worst_quadrant=100*rates.min(),travel_km=traveled,aid_per_km=served.sum()/max(traveled,1e-9)),served,trace

# Evolution of shared team policy; each genome contains four weights.
# Safety here means a minimum regional service target, not physical safety.
P=12; G=12; FLOOR=10.; REPS=10
fixed=np.array([1,.5,.5,.25]); methods=['Standard','Memory','Safety','GENESIS']
def evaluate(w, cases):
    m=[simulate(d,s,w)[0] for d,s in cases]
    return np.array([[a['coverage'],a['worst_quadrant'],a['travel_km'],a['aid_per_km']] for a in m])
def rank(m,safe):
    cov=m[:,0].mean(); deficit=np.maximum(FLOOR-m[:,1],0).mean()
    return (cov - float(safe)*deficit,)
def evolve(cases, seed, memory=None, safe=0):
    rng=np.random.default_rng(seed); pool=rng.uniform(0,1,(P,4)); pool[0]=fixed
    if memory is not None: pool[1:1+len(memory)]=memory
    history=[]; best=None; bestkey=None; archive=[]
    for g in range(G):
        metrics=[evaluate(w,cases) for w in pool]; keys=[rank(m,safe) for m in metrics]
        order=sorted(range(P),key=lambda i:keys[i],reverse=True)
        i=order[0]
        if bestkey is None or keys[i]>bestkey: bestkey=keys[i]; best=pool[i].copy()
        archive=[pool[i].copy() for i in order[:3]]
        history.append((g,metrics[i][:,0].mean(),metrics[i][:,1].mean(),np.maximum(FLOOR-metrics[i][:,1],0).mean()))
        parents=pool[order[:4]]; children=parents[rng.integers(0,4,P-4)]+rng.normal(0,.15,(P-4,4)); pool=np.vstack([parents,np.clip(children,0,1)])
    return best,np.array(archive),history
# A distinct crisis family: changed hotspot width; same agent budget.
def crisis(seed):
    d,s=scenario(seed); rng=np.random.default_rng(seed+90000)
    center=rng.choice(occupied,p=pop[occupied]/pop.sum()); intensity=.05+.95*np.exp(-D[center]**2/(2*2.0**2)); d=pop*intensity; d=d/d.sum()*1000
    return d,s
