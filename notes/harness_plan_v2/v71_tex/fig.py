import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
BLUE, ORANGE, AQUA, INK2, GRID = "#257de0", "#f47230", "#00b894", "#666666", "#e6e6e6"
D=30
rows=[("change map",None),("Look 1: 6 even frames",("dots",[0,6,12,18,24,30],INK2)),("Look 2: 9 frames (grader)",("dots",[9,10,11,14,15,16,20,21,22],AQUA)),
      ("True: drinking from",("bars",[(10,15)],BLUE)),("True: putting down",("bars",[(20.5,21.5)],BLUE)),
      ("After look 1: drinking",("bars",[(9,15)],"#bbbbbb")),("Final: drinking",("bars",[(9.5,15.5)],ORANGE)),("Final: putting down",("bars",[(20.5,21.5)],ORANGE))]
fig,ax=plt.subplots(figsize=(7.2,3.6)); n=len(rows)
for i,(lab,spec) in enumerate(rows):
    y=n-1-i; ax.text(-0.6,y,lab,ha="right",va="center",fontsize=8.5)
    if spec is None:
        ax.add_patch(Rectangle((22,y-0.35),8,0.7,color="#eeeeee",lw=0)); ax.text(26,y,"quiet",ha="center",va="center",fontsize=7,color=INK2)
        for t,s in [(3,"weak"),(10,"strong"),(15,"strong"),(21,"strong")]:
            h=0.35 if s=="strong" else 0.15; ax.plot([t,t],[y-h,y+h],color=ORANGE,lw=2 if s=="strong" else 1)
            ax.text(t,y+0.45,f"{t}",ha="center",fontsize=7,color=ORANGE)
    elif spec[0]=="dots": ax.scatter(spec[1],[y]*len(spec[1]),s=14,color=spec[2],zorder=3)
    else:
        for a,b in spec[1]: ax.add_patch(Rectangle((a,y-0.27),b-a,0.54,color=spec[2],lw=0))
ax.set_xlim(0,D); ax.set_ylim(-0.7,n-0.2); ax.set_yticks([]); ax.set_xticks(range(0,31,3)); ax.grid(axis="x",color=GRID,lw=0.6); ax.set_axisbelow(True)
for s in ("top","right","left"): ax.spines[s].set_visible(False)
ax.set_xlabel("time (s)",fontsize=9)
fig.savefig("fig_simple.pdf",bbox_inches="tight")
