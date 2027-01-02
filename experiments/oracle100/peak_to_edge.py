import json,os,numpy as np
from oracle import videos,peaks,merge,is_spatial
V=videos();W=1.0;rng=np.random.default_rng(0)
def edges(v,short):
    return [x for s,p,o,sp in v["rel"] if not is_spatial(p) for a,b in merge(sp) if not short or 1-1e-6<=b-a<=4+1e-6 for x in(a,b) if .3<x<v["D"]-.3]
hit=lambda E,P:sum(any(abs(e-p)<=W for p in P) for e in E)
def rand(D,k):
    """k random times at least 2 s apart, like the real peaks"""
    out=[];n=0
    while len(out)<k and n<2000:
        x=rng.uniform(0,D);n+=1
        if all(abs(x-y)>=2 for y in out):out.append(x)
    return out
def report(name,pf):
    P={v["id"]:pf(v) for v in V}
    for lab,sh in(("short 1-4 s",1),("all actions",0)):
        E={v["id"]:edges(v,sh) for v in V};n=sum(map(len,E.values()));h=sum(hit(E[v["id"]],P[v["id"]]) for v in V)
        r=np.array([[hit(E[v["id"]],rand(v["D"],len(P[v["id"]]))) for v in V] for _ in range(40)]).mean(0)
        d=np.array([[len(E[v["id"]]),hit(E[v["id"]],P[v["id"]]),x] for v,x in zip(V,r)]);b=[(lambda s:100*(s[1]-s[2])/s[0])(d[rng.integers(0,len(V),len(V))].sum(0)) for _ in range(2000)]
        pn=sum(map(len,P.values()));pr=100*sum(any(abs(e-p)<=W for e in edges(v,0)) for v in V for p in P[v["id"]])/pn
        print(f"{name:26}{lab:12} recall {100*h/n:5.1f}%  random {100*r.sum()/n:5.1f}%  gain {100*(h-r.sum())/n:+5.1f} [{np.percentile(b,2.5):+.1f},{np.percentile(b,97.5):+.1f}]  precision {pr:.0f}%  peaks/video {pn/len(V):.1f}  edges {n}")
        for s in(("vidor","epic_kitchen","ego4d") if sh else ()):
            m=[k for k,v in enumerate(V) if v["src"]==s];q=d[m].sum(0);print(f"      {s:14} recall {100*q[1]/q[0]:.0f}%  random {100*q[2]/q[0]:.0f}%  edges {int(q[0])}")
for s in sorted(os.listdir("sig")):report(s,lambda v,s=s:peaks(s,v))
K=min(len(peaks(s,v)) for s in os.listdir("sig") for v in V)
print("\nSame number of peaks for every signal (fewest of the three, per video):")
for s in sorted(os.listdir("sig")):report(s+" matched",lambda v,s=s:peaks(s,v)[:min(len(peaks(z,v)) for z in os.listdir("sig"))])
