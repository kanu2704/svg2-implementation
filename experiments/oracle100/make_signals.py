"""Three change signals at 1 value per second. pixel = the agent's own scan; clip = same formula on CLIP features;
flow = optical-flow energy after removing the global (camera) motion, mean over the second around t."""
import sys,json,os,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor,ProcessPoolExecutor
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib'))
import frames_real as fr
cv2.setNumThreads(1)
def read(i):
    c=cv2.VideoCapture(f"vid/{i}.mp4");fps=c.get(5) or 5;F=[];G=[];k=0
    step=max(1,round(fps/5))                         # 5 fps is the annotation rate
    while True:
        if not c.grab():break
        if k%step==0:
            ok,f=c.retrieve()
            if not ok:break
            g=cv2.resize(f,(160,90));G.append(cv2.cvtColor(g,cv2.COLOR_BGR2GRAY));F.append(cv2.resize(f,(256,256),interpolation=cv2.INTER_AREA)[...,::-1] if (k//step)%5==0 or True else None)
        k+=1
    return fps/step,F,G
class VR:
    def __init__(s,F,fps):s.F,s.fps=F,fps
    def __len__(s):return len(s.F)
    def get_avg_fps(s):return s.fps
    def __getitem__(s,i):
        class A:
            def asnumpy(_):return s.F[i]
        return A()
def save(n,i,t,s):os.makedirs(f"sig/{n}",exist_ok=True);json.dump({"times":[float(x) for x in t],"score":[float(x) for x in s]},open(f"sig/{n}/{i}.json","w"))
def one(i):
    if os.path.exists(f"sig/clip/{i}.json"):return i,0,0
    fps,F,G=read(i)
    b=fr.base_scan(VR(F,fps),"pixels");T=np.array(b["times"]);save("pixel",i,T,b["busy"])
    e=np.zeros(len(G))
    for k in range(1,len(G)):
        f=cv2.calcOpticalFlowFarneback(G[k-1],G[k],None,.5,3,15,2,5,1.1,0)
        h,w=G[k].shape;ys,xs=np.mgrid[0:h:6,0:w:6];p=np.stack([xs.ravel(),ys.ravel()],1).astype(np.float32);q=p+f[ys,xs].reshape(-1,2)
        M,_=cv2.estimateAffinePartial2D(p,q,method=cv2.RANSAC,ransacReprojThreshold=1.)
        r=q-(p@M[:,:2].T+M[:,2] if M is not None else p+np.median(q-p,0))
        e[k]=np.sort(np.linalg.norm(r,axis=1))[-len(r)//10:].mean()   # strongest 10% of the picture
    t5=np.arange(len(G))/fps;save("flow",i,T,[e[(t5>t-.5)&(t5<=t+.5)].mean() if ((t5>t-.5)&(t5<=t+.5)).any() else 0 for t in T])
    import onnxruntime as ort
    global S
    try:S
    except NameError:
        o=ort.SessionOptions();o.intra_op_num_threads=1;S=ort.InferenceSession("clip.onnx",o,providers=["CPUExecutionProvider"])
    X=np.stack([cv2.resize(F[min(len(F)-1,round(t*fps))],(224,224)) for t in T]).astype(np.float32)/255
    X=((X-[.48145466,.4578275,.40821073])/[.26862954,.26130258,.27577711]).astype(np.float32).transpose(0,3,1,2)
    E=np.concatenate([S.run(["image_embeds"],{"pixel_values":X[j:j+16]})[0] for j in range(0,len(X),16)]);E/=np.linalg.norm(E,axis=1,keepdims=True)
    d=1-(E[1:]*E[:-1]).sum(1);s=np.r_[d[0],(d[1:]+d[:-1])/2,d[-1]]
    save("clip",i,T,s);return i,len(G)/fps,fps
if __name__=="__main__":
    ids=json.load(open("videos100.json"));ids=[i for i in ids if os.path.exists(f"vid/{i}.mp4")]
    a={v["id"]:v["D"] for v in json.load(open("gt100.json"))}
    with ProcessPoolExecutor(4) as ex:
        for i,d,f in ex.map(one,ids):
            if d and i in a and abs(a[i]-d)>1.5:print("length differs",i,a[i],d)
    print("done",{n:len(os.listdir("sig/"+n)) for n in os.listdir("sig")})
