"""
Génère les graphiques du README à partir des résultats du rapport
(tableaux issus des requêtes SQL sur la base MySQL `cvc`).

Utilisation :
    pip install matplotlib numpy
    python scripts/generer_graphiques.py images
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
import os, sys
out = sys.argv[1] if len(sys.argv) > 1 else "images"
os.makedirs(out, exist_ok=True)
plt.rcParams.update({
    "font.family": ["Inter", "DejaVu Sans"], "font.size": 12, "axes.spines.top": False, "axes.spines.right": False,
    "axes.spines.left": False, "axes.edgecolor": "#C9CED6", "axes.titleweight": "bold", "axes.titlesize": 16,
    "axes.titlelocation": "left", "axes.titlepad": 36, "xtick.color": "#4A5361", "ytick.color": "#4A5361",
    "axes.labelcolor": "#4A5361", "figure.dpi": 150, "savefig.bbox": "tight", "savefig.pad_inches": 0.35,
})
INK="#1B2430"; A="#2F5DA8"; B="#E07B39"; MUTED="#B8C4D6"; GRID="#E8EBF0"
def fmt(n, dec=0):
    s = f"{n:,.{dec}f}".replace(",", " ").replace(".", ",")
    return s
def sub(ax, t):
    ax.text(0, 1.03, t, transform=ax.transAxes, fontsize=11, color="#6B7380", va="bottom")
def save(fig, name):
    fig.savefig(f"{out}/{name}.png", facecolor="white"); plt.close(fig)

# 1. Evolution mensuelle
mois=["Mai 2005","Juin 2005","Juil. 2005","Août 2005","Févr. 2006*"]; loc=[1156,2311,6709,5686,182]; ca=[6955.44,9629.89,28368.91,24070.14,514.18]
fig,ax=plt.subplots(figsize=(10,5))
bars=ax.bar(mois,loc,color=[MUTED,MUTED,A,A,MUTED],width=0.62)
for b,l,c in zip(bars,loc,ca):
    ax.text(b.get_x()+b.get_width()/2,b.get_height()+120,fmt(l),ha="center",fontweight="bold",color=INK)
    ax.text(b.get_x()+b.get_width()/2,b.get_height()+520,f"{fmt(c)} $",ha="center",fontsize=10,color="#6B7380")
ax.set_ylim(0,7800); ax.yaxis.set_visible(False)
ax.set_title("Un pic estival très net : juillet = 41,8 % des locations")
sub(ax,"Nombre de locations et chiffre d'affaires par mois   (*février 2006 : début de mois seulement)")
save(fig,"01_evolution_mensuelle")

# 2. Jours de la semaine
jours=["Dim.","Lun.","Mar.","Mer.","Jeu.","Ven.","Sam."]; v=[2320,2247,2463,2231,2200,2272,2311]
fig,ax=plt.subplots(figsize=(10,4.6))
bars=ax.bar(jours,v,color=[A if x==max(v) else MUTED for x in v],width=0.6)
for b,x in zip(bars,v): ax.text(b.get_x()+b.get_width()/2,x+30,fmt(x),ha="center",color=INK,fontsize=11)
ax.set_ylim(0,2750); ax.yaxis.set_visible(False)
ax.set_title("Aucun jour « mort » : l'activité est équilibrée sur la semaine")
sub(ax,"Locations par jour de la semaine (entre 13,7 % et 15,4 % du total)")
save(fig,"02_activite_hebdomadaire")

# 3. Segmentation clients
seg=["Occasionnels\n11–20 locations","Réguliers\n21–30 locations","VIP\n30+ locations"]; n=[56,409,134]; p=[9.3,68.3,22.4]
fig,ax=plt.subplots(figsize=(10,4.2))
bars=ax.barh(seg[::-1],n[::-1],color=[B,A,MUTED],height=0.58)
for b,x,pp in zip(bars,n[::-1],p[::-1]): ax.text(x+6,b.get_y()+b.get_height()/2,f"{x} clients  ·  {fmt(pp,1)} %",va="center",color=INK,fontweight="bold")
ax.set_xlim(0,520); ax.xaxis.set_visible(False); ax.tick_params(axis="y",length=0)
ax.set_title("Une clientèle fidèle : 68 % de réguliers, 22 % de VIP")
sub(ax,"Segmentation des 599 clients selon le nombre de locations sur 266 jours")
save(fig,"03_segmentation_clients")

# 4. Durée des locations
d=["1 jour","2–3 jours","4–7 jours","7+ jours","Non retourné"]; pc=[10.90,21.87,43.92,22.17,1.14]; nb=[1749,3509,7046,3557,183]
fig,ax=plt.subplots(figsize=(10,4.6))
bars=ax.bar(d,pc,color=[MUTED,MUTED,A,MUTED,B],width=0.6)
for b,x,k in zip(bars,pc,nb): ax.text(b.get_x()+b.get_width()/2,x+0.8,f"{fmt(x,1)} %",ha="center",fontweight="bold",color=INK); ax.text(b.get_x()+b.get_width()/2,x+3.6,fmt(k),ha="center",fontsize=10,color="#6B7380")
ax.set_ylim(0,52); ax.yaxis.set_visible(False)
ax.set_title("La majorité des films est gardée 4 à 7 jours")
sub(ax,"Répartition des 16 044 locations par durée — taux de non-retour de 1,14 % seulement")
save(fig,"04_duree_locations")

# 5. Categories
cat=["Sports","Animation","Action","Sci-Fi","Family","Horror","Travel","Music"]; cv=[1179,1166,1112,1101,1096,846,837,830]
fig,ax=plt.subplots(figsize=(10,5.2))
cols=[A]*5+[B]*3
bars=ax.barh(cat[::-1],cv[::-1],color=cols[::-1],height=0.62)
for b,x in zip(bars,cv[::-1]): ax.text(x+10,b.get_y()+b.get_height()/2,fmt(x),va="center",color=INK)
ax.set_xlim(0,1320); ax.xaxis.set_visible(False); ax.tick_params(axis="y",length=0)
ax.set_title("Les films grand public dominent le catalogue")
sub(ax,"Locations par catégorie : top 5 (bleu) et 3 catégories les moins louées (orange)")
save(fig,"05_categories")

# 6. Tranches de prix
tr=["< 2 $","2–3,99 $","4–5,99 $","6–7,99 $","8 $ et +"]; t=[22.69,29.03,31.76,11.18,5.34]; c=[6.26,22.32,39.66,19.61,12.17]
import numpy as np
x=np.arange(len(tr)); w=0.38
fig,ax=plt.subplots(figsize=(10,4.8))
b1=ax.bar(x-w/2,t,w,color=MUTED,label="% des transactions"); b2=ax.bar(x+w/2,c,w,color=A,label="% du chiffre d'affaires")
for bs in (b1,b2):
    for b in bs: ax.text(b.get_x()+b.get_width()/2,b.get_height()+0.6,f"{fmt(b.get_height(),1)}",ha="center",fontsize=10,color=INK)
ax.set_xticks(x,tr); ax.set_ylim(0,46); ax.yaxis.set_visible(False)
ax.legend(frameon=False,loc="upper right")
ax.set_title("La tranche 4–5,99 $ pèse 40 % du chiffre d'affaires")
sub(ax,"Part des transactions et du chiffre d'affaires par tranche de prix (en %)")
save(fig,"06_tranches_prix")

# 7. Magasins
ind=["Clients","Locations","Chiffre d'affaires ($)"]; L=[326,8747,36997.53]; W_=[273,7297,30409.03]; ec=["+19,4 %","+19,9 %","+21,7 %"]
fig,axs=plt.subplots(1,3,figsize=(12,5.2))
for ax,i,l,w_,e in zip(axs,ind,L,W_,ec):
    bs=ax.bar(["Lethbridge","Woodridge"],[l,w_],color=[A,MUTED],width=0.6)
    for b,val in zip(bs,[l,w_]): ax.text(b.get_x()+b.get_width()/2,val*1.02,fmt(val),ha="center",fontweight="bold",color=INK,fontsize=13)
    ax.tick_params(axis="x",labelsize=12,length=0)
    ax.set_ylim(0,max(l,w_)*1.25); ax.yaxis.set_visible(False)
    ax.set_title(i,fontsize=13,loc="center",pad=10); ax.text(0.5,-0.16,f"Écart : {e}",transform=ax.transAxes,ha="center",color=B,fontweight="bold",fontsize=12)
fig.suptitle("Lethbridge surperforme Woodridge sur tous les indicateurs",x=0.02,ha="left",fontweight="bold",fontsize=16,color=INK)
fig.tight_layout(rect=(0,0.02,1,0.95))
save(fig,"07_comparaison_magasins")

# 8. Pays
pays=["Inde","Chine","États-Unis","Japon","Mexique"]; cl=[60,53,36,31,30]; rv=[6628.28,5798.74,4110.32,3470.75,3307.04]
fig,ax=plt.subplots(figsize=(10,4.4))
bars=ax.barh(pays[::-1],cl[::-1],color=A,height=0.6)
for b,x,r in zip(bars,cl[::-1],rv[::-1]): ax.text(x+0.8,b.get_y()+b.get_height()/2,f"{x} clients  ·  {fmt(r)} $",va="center",color=INK)
ax.set_xlim(0,85); ax.xaxis.set_visible(False); ax.tick_params(axis="y",length=0)
ax.set_title("Une clientèle internationale : 20 pays représentés")
sub(ax,"Top 5 des pays par nombre de clients (et chiffre d'affaires généré)")
save(fig,"08_top_pays")
print(f"Graphiques enregistrés dans {out}/")
