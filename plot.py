"""plot.py: DOS of MoS2 and LDOS integrated over the cell, from MoS2/*.txt (energy, DOS, integrated LDOS; made by ratio.py)"""
import numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
plt.rcParams.update({"font.family":"Liberation Sans","font.size":9,"mathtext.fontset":"custom","mathtext.it":"Liberation Sans:italic","mathtext.rm":"Liberation Sans"})
b,p=(np.loadtxt(f"MoS2/{n}.txt") for n in ("before","pr")); fig,ax=plt.subplots(figsize=(4.6,3.3))
ax.plot(b[:,0],b[:,1],color="black",lw=3,label="DOS (reference)"); ax.plot(b[:,0],b[:,2],color="tab:red",lw=1.2,label="LDOS integrated over the cell,\ncurrent CP2K master"); ax.plot(p[:,0],p[:,2],color="tab:blue",lw=1.2,ls="--",label="LDOS integrated over the cell,\nthis pull request")
for n,d in (("before",b),("pr",p)):
    for o,s in (("occupied",d[:,0]<.5),("empty",d[:,0]>.5)):
        s&=d[:,1]>.1*d[:,1].max(); r=d[s,2]/d[s,1]; print(n,o,"LDOS/DOS from",r.min().round(4),"to",r.max().round(4))
ax.set_xlabel("$E$ − $E_\\mathrm{VBM}$ (eV)"); ax.set_ylabel("Density of states (1/eV)"); ax.set_title("Monolayer MoS₂, 8×8 cell, 2×2 k-point mesh",fontsize=9)
ax.xaxis.set_major_locator(MultipleLocator(1)); ax.grid(True,color="0.85",lw=.5); ax.set_axisbelow(True); ax.set_ylim(0); ax.set_xlim(b[0,0],b[-1,0])
ax.legend(frameon=True,fancybox=False,edgecolor="black",facecolor="white",framealpha=1,fontsize=8); fig.tight_layout(); fig.savefig("MoS2.png",dpi=200)
