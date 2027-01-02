"""Oracle comparison: perfect reading, real notebook code, exactly matched frame counts. No model calls.
usage: oracle.py N,N,N [method ...]   signals are read from sig/<name>/<video>.json"""
import json,os,re,sys,subprocess
from concurrent.futures import ProcessPoolExecutor
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(HERE);sys.path.insert(0,HERE+"/lib")
from notebook import Notebook
from relation_kinds import is_spatial,norm_pred
def merge(s,gap=0):
    o=[]
    for a,b in sorted(s):
        if o and a-o[-1][1]<=gap:o[-1][1]=max(b,o[-1][1])
        else:o.append([a,b])
    return o
def tiou(A,B):
    A,B=merge(A),merge(B);L=lambda s:sum(b-a for a,b in s)
    i=sum(max(0,min(b,d)-max(a,c)) for a,b in A for c,d in B);u=L(A)+L(B)-i
    return i/u if u>0 else 0.
on=lambda sp,t:any(a<=t<=b for a,b in sp)
def notebook(v,looks):
    nb=Notebook(v["D"]);n=len(v["rel"]);ids=[f"E{i+1}" for i in range(2*n)]
    nb.add_entities([{"id":e,"category":"x"} for e in ids],1)
    for l,T in enumerate(looks):
        nb.add_look([{"t":t,"visible":ids,"states":[],"actions":[[f"E{2*i+1}",r[1],f"E{2*i+2}"] for i,r in enumerate(v["rel"]) if on(r[3],t)]} for t in T],T,l+1)
    return nb
def even(D,n):return [float(x) for x in np.linspace(0,D,n)]
MIN=.25
def add(T,t,D,cap):
    if len(T)<cap and 0<=t<=D and all(abs(t-u)>=MIN for u in T):T.append(float(t));return 1
    return 0
def fill(T,D,n):
    while len(T)<n:
        xs=sorted(set([0.,D]+T));g,a=max((b-a,a) for a,b in zip(xs,xs[1:]))
        T.append(a+g/2)
    return T
def peaks(sig,v):
    """the agent's own peak picker: best first, at least 2 s apart"""
    d=json.load(open(f"sig/{sig}/{v['id']}.json"));t,s=np.array(d["times"]),np.array(d["score"],float)
    if len(t)<3:return []
    thr=s.mean()+.5*s.std();c=[(s[i],t[i]) for i in range(len(t)) if s[i]>thr and (i==0 or s[i]>=s[i-1]) and (i+1==len(t) or s[i]>=s[i+1])]
    out=[]
    for _,x in sorted(c,reverse=True):
        if all(abs(x-y)>=2 for y in out):out.append(float(x))
    return out
def m_even(v,n):return [even(v["D"],n)]
def m_peaks(v,n,sig):
    T=[];P=peaks(sig,v)
    for off in(.5,1.,1.5,2.,0.,2.5,3.):           # widen around the same peaks until the budget is used
        for p in P:
            for t in(p-off,p+off):add(T,t,v["D"],n)
    return [sorted(fill(T,v["D"],n))]
def m_hybrid(v,n,sig,share=.5):
    T=even(v["D"],max(2,round(n*share)))
    for p in peaks(sig,v):
        for t in(p-.5,p+.5):add(T,t,v["D"],n)
    return [sorted(fill(T,v["D"],n))]
def m_gap(v,n,share=.5,rounds=3):
    """even backbone, then bisect the widest gap next to an OPEN notebook edge (seen once / rough)"""
    looks=[even(v["D"],max(2,round(n*share)))]
    for r in range(rounds):
        seen=sorted(t for T in looks for t in T);k=(n-len(seen))//(rounds-r)
        if k<=0:continue
        nb=notebook(v,looks);xs=sorted(set([0.,v["D"]]+seen));edge=set()
        for _,_,p in nb.open_items():
            a=[t for t in seen if t<p["first"]];b=[t for t in seen if t>p["last"]]
            if a:edge.add((a[-1],p["first_raw"] if "first_raw" in p else min(seen,key=lambda t:abs(t-p["first"]))))
            if b:edge.add((min(seen,key=lambda t:abs(t-p["last"])),b[0]))
        gaps=[(b-a,a,b) for a,b in edge if b>a];rest=[(b-a,a,b) for a,b in zip(xs,xs[1:]) if (a,b) not in edge and b>a];new=[]
        while len(new)<k:
            pool=gaps if gaps and max(gaps)[0]>=2*MIN else rest
            g=max(pool);pool.remove(g);w,a,b=g;m=(a+b)/2;new.append(m);pool+=[(w/2,a,m),(w/2,m,b)]
        looks.append(sorted(new))
    return looks
def evaluate(v,looks):
    nb=notebook(v,looks);res=[]
    for i,(s,p,o,sp) in enumerate(v["rel"]):
        k=(f"E{2*i+1}",norm_pred(p),f"E{2*i+2}");P=[(x["start"],x["end"]) for x in nb.pieces(k)] if k in nb.marks else []
        longest=max(b-a for a,b in merge(sp));act=not is_spatial(p)
        seen=bool([1 for x in (nb.marks.get(k) or {}).values() if x=="yes"])
        res.append((act,act and longest<=4+1e-6 and longest>=1-1e-6,act and longest<5,seen,seen and tiou(merge(P,1.5),sp)>=.5))
    return res
def job(a):
    v,name,f,n=a
    looks=METHODS[f](v,n);N=sum(map(len,looks));return name,v["id"],N,evaluate(v,looks)
METHODS={"1 even":m_even,"4 gap 1/2":m_gap,"4 gap 3/4":lambda v,n:m_gap(v,n,.75)}
for s in sorted(os.listdir("sig")) if os.path.isdir("sig") else []:
    METHODS[f"2 peaks only [{s}]"]=lambda v,n,s=s:m_peaks(v,n,s)
    METHODS[f"3 hybrid [{s}]"]=lambda v,n,s=s:m_hybrid(v,n,s)
    METHODS[f"3 hybrid 3/4 [{s}]"]=lambda v,n,s=s:m_hybrid(v,n,s,.75)
def videos():
    return json.load(open("gt100.json"))
def f1(rows,c):
    g=sum(r[c] if c>=0 else 1 for r in rows);w=sum(r[3] for r in rows if c<0 or r[c]);t=sum(r[4] for r in rows if c<0 or r[c])
    return 200*t/(g+w) if g+w else 0,100*t/max(g,1)
if __name__=="__main__":
    V=videos();Ns=[int(x) for x in sys.argv[1].split(",")];out={}
    with ProcessPoolExecutor(4) as ex:
        for n in Ns:
            for name,i,N,r in ex.map(job,[(v,m,m,n) for m in METHODS for v in V],chunksize=8):
                assert N==n,(name,i,N,n);out.setdefault((n,name),{})[i]=r
    rng=np.random.default_rng(0);ids=[v["id"] for v in V];B=[rng.integers(0,len(ids),len(ids)) for _ in range(2000)]
    cnt=lambda d,c:np.array([[sum(1 for r in d[i] if c<0 or r[c]),sum(r[3] for r in d[i] if c<0 or r[c]),sum(r[4] for r in d[i] if c<0 or r[c])] for i in ids])
    F=lambda x:200*x[2]/max(x[0]+x[1],1)
    for n in Ns:
        print(f"\n### {n} frames   (GT: all {sum(len(v['rel']) for v in V)}, short actions 1-4 s: {int(cnt(out[(n,'1 even')],1)[:,0].sum())})\n{'method':30} all F1  (vs even [95%])            short F1 (vs even [95%])           short recall")
        for m in METHODS:
            d=out[(n,m)];s=f"{m:30}"
            for c in(-1,1):
                x,y=cnt(d,c),cnt(out[(n,"1 even")],c);df=[F(x[b].sum(0))-F(y[b].sum(0)) for b in B]
                s+=f" {F(x.sum(0)):5.1f}  {F(x.sum(0))-F(y.sum(0)):+5.1f} [{np.percentile(df,2.5):+5.1f},{np.percentile(df,97.5):+5.1f}]      "
            x=cnt(d,1).sum(0);print(s+f" {100*x[2]/x[0]:5.1f}")
    json.dump({f"{n}|{m}":d for (n,m),d in out.items()},open("results/per_relation.json","w"))
