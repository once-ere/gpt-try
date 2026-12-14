"""Black-and-white readable diagnostic plots. Energy unit E0 is arbitrary."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,
                     'legend.frameon':False,'pdf.fonttype':42,'axes.axisbelow':True})
folder=Path("figures")
folder.mkdir(exist_ok=True)
blue,red="#006894","#AD4300"
def plot(key,xlabel,ylabel):
    global fig,ax,name
    fig,ax=plt.subplots(figsize=(3.33,2.53),layout='constrained')
    name=key
    ax.set(xlabel=xlabel,ylabel=ylabel)
    ax.grid(axis='y',color='0.87',lw=.6)
def save(loc='best'):
    ax.legend(loc=loc,fontsize=8)
    fig.savefig(folder/(name+".pdf"),metadata={"CreationDate":None})
    fig.savefig(folder/(name+".png"),dpi=200)
    plt.close(fig)
    print("F",name)
x=np.linspace(0,3.4,301)
plot("saddle",r"Pair amplitude $|\Delta|/E_0$",r"Energy per orbital $/E_0$")
ax.plot(x,x*x/4+.5-np.hypot(x,.5),color=blue,label="Stationary functional")
ax.plot([np.sqrt(15)/2],[-9/16],'o',color=red,label="Minimum")
ax.axhline(0,color='0.2',ls=':',lw=.8)
save()
plot("levels",r"Fermions in four orbitals",r"Lowest energy $/E_0$")
for b,style,color in [(0,'o-',blue),(1,'s--',red)]:
    k=np.arange(5-b)
    energies=k+b/2-k*(5-b-k)
    ax.plot(2*k+b,energies,style,c=color,label=['Even','Odd'][b])
    assert min(energies)==[-4,-1.5][b]
ax.set_xticks(range(9))
save('upper center')
plot("gauge",r"Triplet to doublet ratio $w/v$",r"Vector mass $/v$")
r=np.linspace(0,1,201)
ax.plot(r,np.sqrt(1+2*r*r)/2,color=blue,label="Two equal masses")
ax.plot(r,np.sqrt(1+4*r*r)/np.sqrt(2),ls='--',color=red,label="Neutral massive")
ax.plot(r,0*r,':',color='black',label="Residual generator")
ax.set_ylim(-.09,2.05)
save()
plot("cosmos",r"Proper time $t/t_0$",r"Relative scale $a(t)/a(t_0)$")
t=np.linspace(.1,2,201)
ax.plot(t,t**(2/3),color=blue,label="Pressureless source")
ax.plot(t,np.exp(2*(t-1)/3),ls='--',color=red,label="Constant energy")
save('upper left')
plot("static",r"Position $x/L$",r"Local energy $/E_{\rm coord}$")
r=np.linspace(-.8,2,301)
ax.plot(r,1/(1+r*r),'--',color=red,label="Quadratic lapse")
ax.plot(r,1/(1+r),color=blue,label="Linear lapse")
save()
plot("boost",r"Rapidity $\chi$ (dimensionless)",r"Relative matrix element")
r=np.linspace(0,2,301)
ax.plot(r,np.exp(-r),color=red,label="Density, entry 11")
ax.plot(r,1+0*r,'--',color=blue,label="Scalar, entry 13")
ax.plot([np.log(4)],[.25],'o',color='black',label="Test boost")
ax.set_ylim(.05,1.15)
save('center right')
plot("binding",r"Trial length $b/b_*$",r"Trial energy $/|E_*|$")
r=np.linspace(.43,4,301)
ax.plot(r,1/r**2-2/r,color=blue,label="Newtonian pair")
ax.plot([1],[-1],"o",color=red,label="Minimum")
ax.axhline(0,color="black",ls=":",lw=.7)
save()
