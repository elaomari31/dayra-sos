"""Compact the downloaded data. usage: build_map.py INDIR OUTDIR NAME W,S,E,N"""
import sys, json, re, collections
from shapely.geometry import shape, box
from shapely.ops import linemerge, unary_union
i,o,name=sys.argv[1:4]; W,S,E,N=map(float,sys.argv[4].split(","))
L=lambda t:json.load(open(f"{i}/{t}.geojson"))["features"]
B=box(W,S,E,N)
def enc(cs):  # delta-coded ints, 1e-5 degrees, lat,lng
    r=[];a=b=0
    for x,y in cs:
        X,Y=round(x*1e5),round(y*1e5); r+=[Y-b,X-a]; a,b=X,Y
    return r
def lines(g): return [g] if g.geom_type=="LineString" else [x for x in getattr(g,"geoms",[]) if x.geom_type=="LineString"]
G=collections.defaultdict(list); T=collections.defaultdict(list)
K={"motorway":"a","trunk":"a","primary":"b","secondary":"c","tertiary":"d","tram":"t"}
for f in L("segment"):
    c=f["properties"]["class"]; g=shape(f["geometry"])
    if c in K: G[K[c]].append(g)
    elif c in("residential","living_street","unclassified","pedestrian"): T["r"].append(g)
def pack(gs,tol):
    m=linemerge(gs).intersection(B); return [l.simplify(tol) for l in lines(m)]
roads={k:[enc(l.coords) for l in pack(v,.00005)] for k,v in G.items()}
tiles=collections.defaultdict(list)
for l in pack(T["r"],.00006):
    c=l.interpolate(.5,normalized=True); tiles[f"{int((c.x-W)/.02)}_{int((c.y-S)/.02)}"].append(enc(l.coords))
sea=unary_union([shape(f["geometry"]).buffer(0) for f in L("water") if f["properties"]["subtype"] in("ocean","river","lake","reservoir") and "Polygon" in f["geometry"]["type"]]).intersection(B).simplify(.00005)
polys=[sea] if sea.geom_type=="Polygon" else [p for p in sea.geoms if p.geom_type=="Polygon"]
seaj=[[enc(r.coords) for r in [p.exterior,*p.interiors]] for p in polys]
pl=[];seen=set()
for f in L("division"):
    n=f["properties"]["names"] or {}; s=n.get("primary") or ""
    if re.search("Arrond|Préf|Pach|Place|Parvis",s) or f["properties"]["subtype"] not in("microhood","neighborhood","macrohood","locality"): continue
    com=n.get("common") or {}; com=dict(com) if not isinstance(com,dict) else com
    ar=com.get("ar") or " ".join(re.findall(r"[\u0600-\u06ff]+",s))
    if not ar or ar in seen: continue
    seen.add(ar)
    x,y=f["geometry"]["coordinates"]
    if not(W<x<E and S<y<N): continue
    pl.append([ar,round(y,5),round(x,5),1 if f["properties"]["subtype"]in("macrohood","locality") else 2])
json.dump({"roads":roads,"sea":seaj,"places":pl,"box":[W,S,E,N]},open(o+"/"+name+".json","w"),ensure_ascii=False,separators=(",",":"))
json.dump(tiles,open(o+"/"+name+"-streets.json","w"),separators=(",",":"))
print({k:len(v) for k,v in roads.items()},len(tiles),"sea",sea.area,len(pl)); print(pl)
