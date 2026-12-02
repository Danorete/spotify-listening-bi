"""Compare Spotify Wrapped 2026 top 10 songs with my own counts from the export.
Wrapped numbers are typed in from the Wrapped screens (Jan 1 - Nov 15, 2026).
My counts come from data/track_summary.csv (Nov 6, 2025 - Nov 6, 2026)."""
import os, pandas as pd, matplotlib.pyplot as plt
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WRAPPED = [("Tezzus","Crakkin (The Øne)",185),("Pz'","Swagger Jackin",140),("Pz'","All Of Me",121),
  ("Pz'","First Date",116),("Pz'","Hedis Bussin'",115),("Sk8star","NSD (with Tezzus & diamond*)",112),
  ("Ken Carson","Run + Ran",107),("Glokk40Spaz","Real RokkStar",100),("Swapa","heights",96),("Pz'","Best Me",94)]
t = pd.read_csv(os.path.join(root,"data","track_summary.csv"))
rows=[]
for a,s,w in WRAPPED:
    r=t[(t.artist==a)&(t.track==s)].iloc[0]
    rows.append((s.split(" (with")[0], a, w, r.streams-r.skips, r.streams))
df=pd.DataFrame(rows,columns=["song","artist","wrapped","mine_30s","all_plays"])
df.to_csv(os.path.join(root,"data","wrapped_vs_mine_top10.csv"),index=False)
print(df.to_string(index=False))

BG,TX,TX2,GRID="#191919","#efefef","#9c9c9c","#383838"; BLUE,ORANGE="#338ced","#e76624"
plt.rcParams.update({"font.family":"DejaVu Sans"})
fig,ax=plt.subplots(figsize=(10.8,13.5),dpi=200); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
y=list(range(len(df)))[::-1]
for yi,(_,r) in zip(y,df.iterrows()):
    ax.plot([r.mine_30s,r.all_plays],[yi,yi],color=GRID,lw=2,zorder=1)
    ax.scatter(r.all_plays,yi,s=110,facecolor=BG,edgecolor=TX2,lw=2,zorder=2)
    ax.scatter(r.wrapped,yi,s=420,facecolor="none",edgecolor=ORANGE,lw=2.5,zorder=3)
    ax.scatter(r.mine_30s,yi,s=110,color=BLUE,zorder=4)
    ax.text(-0.52,yi+0.13,f"{r.song}",color=TX,fontsize=15,ha="left",va="center",fontweight="bold",transform=ax.get_yaxis_transform())
    ax.text(-0.52,yi-0.25,f"{r.artist}",color=TX2,fontsize=12.5,ha="left",va="center",transform=ax.get_yaxis_transform())
    ax.text(1.27,yi,f"{r.wrapped}  vs  {r.mine_30s}",color=TX,fontsize=13.5,ha="right",va="center",transform=ax.get_yaxis_transform())
ax.set_xlim(85,245); ax.set_ylim(-0.8,len(df)-0.3)
ax.set_xticks([100,140,180,220]); ax.tick_params(colors=TX2,labelsize=12,length=0)
ax.set_yticks([]); [s.set_visible(False) for s in ax.spines.values()]
ax.grid(axis="x",color=GRID,lw=1); ax.set_axisbelow(True)
ax.set_xlabel("Times played",color=TX2,fontsize=13,labelpad=10)
# names sit on the left; push them clear of the dots by indenting the plot area
ax.set_position([0.37,0.09,0.44,0.70])
fig.text(0.06,0.955,"My pipeline vs. Spotify Wrapped",color=TX,fontsize=27,fontweight="bold")
fig.text(0.06,0.918,"Wrapped's top 10 songs. When I count only plays of 30 seconds or more,",color=TX2,fontsize=14.5)
fig.text(0.06,0.895,"my numbers land almost on top of Spotify's. #1 matches exactly: 185 and 185.",color=TX2,fontsize=14.5)
# legend
lx,ly=0.06,0.845
for i,(lab,kw) in enumerate([("Spotify Wrapped",dict(s=300,facecolor="none",edgecolor=ORANGE,lw=2.5)),
                            ("My count, plays of 30s+",dict(s=110,color=BLUE)),
                            ("My count, every play incl. skips",dict(s=110,facecolor=BG,edgecolor=TX2,lw=2))]):
    fx=lx+[0,0.27,0.6][i]
    a2=fig.add_axes([fx,ly-0.012,0.025,0.024]); a2.axis("off"); a2.set_facecolor(BG)
    a2.scatter([0.5],[0.5],**kw); a2.set_xlim(0,1); a2.set_ylim(0,1)
    fig.text(fx+0.03,ly,lab,color=TX,fontsize=13,va="center")
fig.text(0.94,0.81,"Wrapped vs mine",color=TX2,fontsize=12,ha="right")
fig.text(0.06,0.035,"Wrapped covers Jan 1 to Nov 15, 2026. My export covers Nov 6, 2025 to Nov 6, 2026, so small gaps are expected.",color=TX2,fontsize=11)
fig.text(0.06,0.015,"Source: my Spotify extended streaming history, cleaned in Python and pandas.",color=TX2,fontsize=11)
out=os.path.join(root,"linkedin","images","5_wrapped_vs_mine.png")
fig.savefig(out,facecolor=BG); print("saved",out)
