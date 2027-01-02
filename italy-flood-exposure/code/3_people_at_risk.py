import json,urllib.request,concurrent.futures as cf
B="https://idrogeo.isprambiente.it/geoserver/idrogeo/wms?service=WMS&version=1.1.1&request=GetFeatureInfo&srs=EPSG:3035&styles=&layers=idrogeo:comuni_pir_pop_idr&query_layers=idrogeo:comuni_pir_pop_idr&info_format=application/json&feature_count=5000&width=101&height=101&x=50&y=50&buffer=51"
O={};one=[]
def g(b):
    for k in range(4):
        try:
            j=json.loads(urllib.request.urlopen(f"{B}&bbox={b[0]},{b[1]},{b[0]+100000},{b[1]+100000}",timeout=60).read())['features']
            return [f['properties'] for f in j]
        except Exception as e:er=e
    print(b,er);return []
J=[(4040000+x*100000,1380000+y*100000) for x in range(12) for y in range(14)]
with cf.ThreadPoolExecutor(5) as e:
    for L in e.map(g,J):
        for p in L:
            one=one or [p];O[p.get('pro_com') or p.get('uid')]=p
print(one);print(len(O));json.dump(list(O.values()),open('bulk.json','w'))
for k in one[0]:
    if 'p2' in k:print(k,sum(float(p[k] or 0) for p in O.values()))

import json,urllib.request
O={p['pro_com']:p for p in json.load(open('bulk.json'))};R=json.load(open('pir_comuni.json',encoding='utf8'));out=[];n=0
for r in R:
    p=O.get(r['pro_com'])
    if p is None:
        q=json.loads(urllib.request.urlopen(f"https://idrogeo.isprambiente.it/api/pir/comuni/{r['uid']}",timeout=40).read());n+=1
        p=q
    out.append([r['uid'],r['nome'],r['cod_reg'],0,p['pop_idr_p3'],p['pop_idr_p2'],0,0])
json.dump(out,open('com_risk.json','w'));print(len(out),'extra',n,sum(o[5] or 0 for o in out))
