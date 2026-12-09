import json,re,sys
bsc=json.load(open('/tmp/dl/bsc/bsc5.json'))
nav={"Acamar":("θ","Eri"),"Achernar":("α","Eri"),"Acrux":("α","Cru"),"Adhara":("ε","CMa"),"Aldebaran":("α","Tau"),"Alioth":("ε","UMa"),"Alkaid":("η","UMa"),"Al Na'ir":("α","Gru"),"Alnilam":("ε","Ori"),"Alphard":("α","Hya"),"Alphecca":("α","CrB"),"Alpheratz":("α","And"),"Altair":("α","Aql"),"Ankaa":("α","Phe"),"Antares":("α","Sco"),"Arcturus":("α","Boo"),"Atria":("α","TrA"),"Avior":("ε","Car"),"Bellatrix":("γ","Ori"),"Betelgeuse":("α","Ori"),"Canopus":("α","Car"),"Capella":("α","Aur"),"Deneb":("α","Cyg"),"Denebola":("β","Leo"),"Diphda":("β","Cet"),"Dubhe":("α","UMa"),"Elnath":("β","Tau"),"Eltanin":("γ","Dra"),"Enif":("ε","Peg"),"Fomalhaut":("α","PsA"),"Gacrux":("γ","Cru"),"Gienah":("γ","Crv"),"Hadar":("β","Cen"),"Hamal":("α","Ari"),"Kaus Australis":("ε","Sgr"),"Kochab":("β","UMi"),"Markab":("α","Peg"),"Menkar":("α","Cet"),"Menkent":("θ","Cen"),"Miaplacidus":("β","Car"),"Mirfak":("α","Per"),"Nunki":("σ","Sgr"),"Peacock":("α","Pav"),"Pollux":("β","Gem"),"Procyon":("α","CMi"),"Rasalhague":("α","Oph"),"Regulus":("α","Leo"),"Rigel":("β","Ori"),"Rigil Kent.":("α","Cen"),"Sabik":("η","Oph"),"Schedar":("α","Cas"),"Shaula":("λ","Sco"),"Sirius":("α","CMa"),"Spica":("α","Vir"),"Suhail":("λ","Vel"),"Vega":("α","Lyr"),"Zubenelgenubi":("α","Lib"),"Polaris":("α","UMi")}
def ra(s):
    h,m,sec=re.findall(r'[\d.]+',s); return (int(h)+int(m)/60+float(sec)/3600)*15
def dec(s):
    sg=-1 if s.strip().startswith('-') else 1
    d,m,sec=re.findall(r'[\d.]+',s); return sg*(int(d)+int(m)/60+float(sec)/3600)
out=[];found={}
for x in bsc:
    try: v=float(x['V'])
    except: continue
    key=(x.get('B','').split()[0] if x.get('B') else '',x.get('C',''))
    name=None
    for n,(b,c) in nav.items():
        if key==(b,c) and n not in found:
            # take brightest component
            name=n
    if name:
        if name in found and found[name]['V']<=v: name=None
    if v>5.0 and not name: continue
    rec={'hr':int(x['HR']),'ra':round(ra(x['RA']),4),'de':round(dec(x['Dec']),4),'V':v,'n':x.get('N',''),'b':(x.get('B','')+' '+x.get('C','')).strip(),'k':int(x.get('K') or 0)}
    if name:
        if name in found: found[name]['nav']=None
        rec['nav']=name; found[name]=rec
    out.append(rec)
for r in out:
    if r.get('nav') is None: r.pop('nav',None)
miss=[n for n in nav if n not in found]
print(len(out),'stars; missing nav:',miss)
for n in ['Sirius','Polaris','Vega','Rigil Kent.','Acrux','Alioth','Suhail']: print(n,found.get(n))
json.dump(out,open('/tmp/build/stars.json','w'),separators=(',',':'),ensure_ascii=False)
# land
g=json.load(open('/tmp/dl/land/ne_50m_land.geojson'))
rings=[]
for f in g['features']:
    geo=f['geometry']; polys=[geo['coordinates']] if geo['type']=='Polygon' else geo['coordinates']
    for p in polys:
        for ring in p:
            o=[];lx=ly=None
            for lon,lat in ring:
                if lx is not None and abs(lon-lx)<0.04 and abs(lat-ly)<0.04: continue
                o+= [round(lon,2),round(lat,2)]; lx,ly=lon,lat
            if len(o)>=6: rings.append(o)
json.dump(rings,open('/tmp/build/land.json','w'),separators=(',',':'))
import os;print(len(rings),'rings',os.path.getsize('/tmp/build/land.json'),os.path.getsize('/tmp/build/stars.json'))
