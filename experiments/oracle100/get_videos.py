import io,json,sys,urllib.request,zipfile,os,time
from concurrent.futures import ThreadPoolExecutor
src,z=sys.argv[1],sys.argv[2];U=f"https://huggingface.co/datasets/Jingkang/PVSG/resolve/main/{z}"
ids=[v["id"] for v in json.load(open("gt100.json")) if v["src"]==src];os.makedirs("vid",exist_ok=True)
class H(io.RawIOBase):
    def __init__(s):s.p=0;s.n=int(s.req("bytes=0-0").headers["Content-Range"].split("/")[1])
    def req(s,r):
        for k in range(5):
            try:return urllib.request.urlopen(urllib.request.Request(U,headers={"Range":r}),timeout=90)
            except Exception as e:err=e;time.sleep(2**k)
        raise err
    def seekable(s):return True
    def readable(s):return True
    def tell(s):return s.p
    def seek(s,o,w=0):s.p=o if w==0 else s.p+o if w==1 else s.n+o;return s.p
    def readinto(s,b):
        if s.p>=s.n or not len(b):return 0
        d=s.req(f"bytes={s.p}-{min(s.n,s.p+len(b))-1}").read();b[:len(d)]=d;s.p+=len(d);return len(d)
names={os.path.splitext(os.path.basename(n))[0]:n for n in zipfile.ZipFile(io.BufferedReader(H(),1<<20)).namelist() if n.lower().endswith((".mp4",".avi",".mov"))}
def one(i):
    p=f"vid/{i}.mp4"
    if os.path.exists(p):return 1
    d=zipfile.ZipFile(io.BufferedReader(H(),8<<20)).read(names[i]);open(p+".t","wb").write(d);os.rename(p+".t",p);return 1
with ThreadPoolExecutor(4) as e:print(src,sum(e.map(one,[i for i in ids if i in names])),"of",len(ids),"missing",[i for i in ids if i not in names])
