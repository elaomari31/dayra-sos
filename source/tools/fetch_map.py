"""Fetch open Overture/OpenStreetMap data . usage: fetch_map.py RELEASE OUTDIR W,S,E,N"""
import sys, os, json, pyarrow as pa, pyarrow.fs as fs, pyarrow.dataset as ds, pyarrow.compute as pc
from shapely import wkb
from shapely.geometry import mapping
rel, out = sys.argv[1:3]
kw={}
p=os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
if p: kw["proxy_options"]=p
s3=fs.S3FileSystem(anonymous=True,region="us-west-2",tls_ca_file_path=os.environ.get("CA","/etc/ssl/certs/ca-certificates.crt"),**kw)
W,S,E,N=map(float,sys.argv[3].split(","))
b=lambda a:pc.field("bbox",a)
f=(b("xmin")<E)&(b("xmax")>W)&(b("ymin")<N)&(b("ymax")>S)
for th,ty,cols in [("base","water",["subtype","class","names"]),("divisions","division",["subtype","names"]),("divisions","division_area",["subtype","names"]),("transportation","segment",["subtype","class","names"])]:
    d=ds.dataset(f"overturemaps-us-west-2/release/{rel}/theme={th}/type={ty}/",filesystem=s3,format="parquet")
    t=d.to_table(filter=f,columns=cols+["geometry"])
    fe=[{"type":"Feature","properties":{c:r[c] for c in cols},"geometry":mapping(wkb.loads(r["geometry"]))} for r in t.to_pylist()]
    json.dump({"type":"FeatureCollection","features":fe},open(f"{out}/{ty}.geojson","w"),default=str)
    print(ty,len(fe),flush=True)
