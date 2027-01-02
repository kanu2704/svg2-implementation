import oracle as O,numpy as np,sys
from oracle import *
V=videos();rng=np.random.default_rng(1)
PK={}
for v in V:
    E=[x for s,p,o,sp in v["rel"] if not is_spatial(p) for a,b in merge(sp) for x in(a,b) if .3<x<v["D"]-.3];out=[]
    for x in rng.permutation(E):
        if all(abs(x-y)>=1 for y in out):out.append(float(x))
    PK[v["id"]]=out
real=O.peaks;O.peaks=lambda s,v:PK[v["id"]] if s=="perfect" else real(s,v)
M={"1 even":m_even,"3 hybrid [pixel]":lambda v,n:m_hybrid(v,n,"pixel"),"3 hybrid [flow]":lambda v,n:m_hybrid(v,n,"flow"),"3 hybrid [PERFECT edges]":lambda v,n:m_hybrid(v,n,"perfect"),"4 gap":m_gap}
ids=[v["id"] for v in V];B=[rng.integers(0,100,100) for _ in range(2000)]
F=lambda x:200*x[2]/max(x[0]+x[1],1)
for n in(16,32,48):
    R={m:{v["id"]:evaluate(v,f(v,n)) for v in V} for m,f in M.items()}
    C=lambda m,c,keep=None:np.array([[sum(1 for r in R[m][i] if c<0 or r[c]),sum(r[3] for r in R[m][i] if c<0 or r[c]),sum(r[4] for r in R[m][i] if c<0 or r[c])] for i in ids])
    print(f"\n{n} frames")
    for m in M:
        s=f"{m:26}"
        for c,l in((-1,"all"),(1,"short")):
            x,y=C(m,c),C("1 even",c);d=[F(x[b].sum(0))-F(y[b].sum(0)) for b in B];s+=f" {l} F1 {F(x.sum(0)):.1f} ({F(x.sum(0))-F(y.sum(0)):+.1f} [{np.percentile(d,2.5):+.1f},{np.percentile(d,97.5):+.1f}])"
        for lab,t in(("<=60s",lambda D:D<=60),("60-120s",lambda D:60<D<=120),(">120s",lambda D:D>120)):
            k=[i for i,v in enumerate(V) if t(v["D"])];s+=f" | short {lab} {F(C(m,1)[k].sum(0)):.0f}"
        print(s)
print("videos per length",[sum(f(v["D"]) for v in V) for f in(lambda D:D<=60,lambda D:60<D<=120,lambda D:D>120)])
