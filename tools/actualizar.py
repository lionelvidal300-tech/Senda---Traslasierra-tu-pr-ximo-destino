"""Refresh OpenStreetMap road geometry and published venue tags in the offline channel."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
from io import BytesIO
from pathlib import Path
import hashlib
import json
import math
import urllib.request

from PIL import Image,ImageDraw,ImageEnhance,ImageFont

root=Path(__file__).resolve().parent.parent
file=root/'manifest.json'
manifest=json.loads(file.read_text())
sources=(
    'https://maps.mail.ru/osm/tools/overpass/api/interpreter',
    'https://overpass-api.de/api/interpreter',
    'https://overpass.kumi.systems/api/interpreter',
)

def query(text):
    from urllib.parse import urlencode
    q=urlencode({'data':text})
    for base in sources:
        try:
            request=urllib.request.Request(base+'?'+q,headers={'User-Agent':'SENDA offline maps weekly; https://github.com/lionelvidal300-tech/Senda---Traslasierra-tu-pr-ximo-destino'})
            with urllib.request.urlopen(request,timeout=70) as result: doc=json.load(result)
            if doc.get('remark') or not isinstance(doc.get('elements'),list):
                raise ValueError('Incomplete Overpass response')
            return doc['elements']
        except (OSError,ValueError) as error: print(base,type(error).__name__,flush=True)
    raise RuntimeError('OpenStreetMap query unavailable. Existing index was preserved.')

def serialized(doc):
    return (json.dumps(doc,ensure_ascii=False,separators=(',',':'))+'\n').encode('utf-8')

def save(name,content):
    hash=hashlib.sha256(content).hexdigest()
    dst=root/'blobs'/hash
    if not dst.exists(): dst.write_bytes(content)
    manifest['files'][name]={'hash':hash,'bytes':len(content)}

def read(name):
    return (root/'blobs'/manifest['files'][name]['hash']).read_bytes()

road_order={
    'path':(1,'#f9efd2'),'footway':(1,'#f9efd2'),'track':(1,'#fcf5dd'),'service':(2,'#fff9e8'),'living_street':(2,'#fff9ea'),
    'residential':(3,'#fffdfa'),'unclassified':(3,'#fcf7e8'),'tertiary':(4,'#fff3c9'),'secondary':(4,'#ffefb5'),
    'primary':(5,'#ffe791'),'trunk':(7,'#ffdd72'),'motorway':(7,'#ffdd72'),
}

def within_rectangle(point,bounds):
    w,s,e,n=bounds
    return w<=point['lon']<=e and s<=point['lat']<=n

def paint(key):
    zone=manifest['zones'][key]
    w,s,e,n=zone['bounds']
    bounds=f'{s},{w},{n},{e}'
    highways='motorway|trunk|primary|secondary|tertiary|unclassified' if key in ('region','valley') else '|'.join(road_order)
    data=query(f'[out:json][timeout:54];(way["highway"~"^({highways})$"]({bounds});way["waterway"~"^(river|stream)$"]({bounds});way["natural"="water"]({bounds}););out geom;')
    if len(data)<16: raise ValueError('Insufficient cartography for '+key)
    art=Image.open(root/'tools/relieve'/f'{key}.webp').convert('RGB')
    width,height=art.size
    def project(p):return ((p['lon']-w)*width/(e-w),(n-p['lat'])*height/(n-s))
    groups={mode:[] for mode in [*road_order,'stream','river','water']}
    for feature in sorted(data,key=lambda item:item['id']):
        tag=feature.get('tags',{})
        line=feature.get('geometry',[])
        mode=tag.get('highway',tag.get('waterway',tag.get('natural')))
        if mode in groups and len(line)>=2 and all(p and 'lat' in p for p in line):
            groups[mode].append([project(p) for p in line])
    rasters={}
    for style in ('terrain','streets'):
        im=art.copy() if style=='terrain' else ImageEnhance.Color(art).enhance(.46)
        draw=ImageDraw.Draw(im)
        for mode in ('water','stream','river'):
            for path in groups[mode]:
                if mode=='water' and path[0]==path[-1]: draw.polygon(path,fill='#8dd1e9')
                else: draw.line(path,fill='#90d3e8',width=7 if mode=='river' else 2,joint='curve')
        for mode,(width_px,color) in road_order.items():
            for path in groups[mode]:
                draw.line(path,fill='#dcc898',width=width_px+2,joint='curve')
                draw.line(path,fill=color,width=width_px,joint='curve')
        existing=[]
        font=ImageFont.load_default(size=20 if key in ('region','valley') else 23)
        for town in towns:
            if not within_rectangle(town,zone['bounds']): continue
            x,y=project(town)
            label_width=draw.textlength(town['name'],font=font)
            rect=(x,y-12,x+label_width+9,y+14)
            if rect[0]<12 or rect[2]>im.width-8 or rect[1]<8 or rect[3]>im.height-8: continue
            if any(rect[0]<b[2]+10 and rect[2]>b[0]-10 and rect[1]<b[3]+6 and rect[3]>b[1]-6 for b in existing): continue
            existing.append(rect)
            draw.ellipse((x-4,y-4,x+4,y+4),fill='#1a563e')
            draw.text((x+8,y),town['name'],font=font,anchor='lm',fill='#184630',stroke_width=2,stroke_fill='#fffce8')
        sink=BytesIO()
        im.save(sink,'WEBP',quality=89,method=5)
        rasters[style]=(sink.getvalue(),im)
    return key,rasters

towns=json.loads((root/'tools/localidades.json').read_text())
rings=json.loads((root/'tools/limites.json').read_text())
def inside_ring(p,ring):
    x,y=p['lon'],p['lat']
    rule=False
    for (a,b),(c,d) in zip(ring,ring[1:]+ring[:1]):
        if (b>y)!=(d>y) and x<(c-a)*(y-b)/(d-b)+a:rule=not rule
    return rule

def nearest(p):
    return min(towns,key=lambda t:(t['lat']-p['lat'])**2+.73*(t['lon']-p['lon'])**2)

def venue_update():
    origin=manifest['zones']['region']['bounds']
    w,s,e,n=origin
    categories={
        'amenity':'restaurant|cafe|fast_food|bar|pub|food_court|ice_cream|pharmacy|hospital|clinic|fuel|bank|atm|bus_station|place_of_worship|marketplace|parking',
        'tourism':'hotel|guest_house|hostel|apartment|chalet|camp_site|caravan_site|museum|gallery|viewpoint|attraction|picnic_site|alpine_hut',
        'shop':'.+','leisure':'park|beach_resort|nature_reserve','natural':'beach|waterfall',
        'highway':'path|footway|cycleway',
    }
    def part(south,north):
        bounds=f'{south},{w},{north},{e}'
        selectors=''.join(f'nwr["name"]["{key}"~"^({regex})$"]({bounds});' for key,regex in categories.items())
        return query('[out:json][timeout:52];('+selectors+');out center;')
    places=json.loads(read(manifest['zones']['region']['index']))
    relation={p['source']:id for id,p in places.items() if p.get('source')}
    fact_fields={'opening_hours':'Horarios','wheelchair':'Accesibilidad','fee':'Entrada','access':'Acceso',
        'dog':'Mascotas','parking':'Estacionamiento','cuisine':'Cocina','phone':'Teléfono','contact:phone':'Teléfono',
        'website':'Sitio web','contact:website':'Sitio web','surface':'Superficie','sac_scale':'Dificultad de senderismo'}
    for elements in (part(s,(s+n)/2),part((s+n)/2,n)):
        for item in elements:
            geo=item.get('center',item)
            if not all(key in geo for key in ('lat','lon')) or not any(inside_ring(geo,ring) for ring in rings): continue
            tag=item.get('tags',{})
            source=item['type']+'/'+str(item['id'])
            id=relation.get(source,f"osm-{item['type']}-{item['id']}")
            point=places.get(id,{})
            category=point.get('category')
            if not category:
                if tag.get('amenity') in ('restaurant','cafe','fast_food','bar','pub','food_court','ice_cream'):category='food'
                elif tag.get('tourism') in ('hotel','guest_house','hostel','apartment','chalet','camp_site','caravan_site','alpine_hut'):category='stay'
                elif tag.get('leisure')=='beach_resort' or tag.get('natural') in ('beach','waterfall'):category='water'
                elif 'shop' in tag:category='shop'
                elif 'highway' in tag:category='trail'
                elif tag.get('amenity') in ('pharmacy','hospital','clinic','fuel','bank','atm','bus_station','parking'):category='service'
                else:category='view'
            if id.startswith('osm-') or not point.get('name'):point['name']=tag['name']
            area=nearest(geo)
            facts={}
            for field,name in fact_fields.items():
                if tag.get(field):facts[name]={'yes':'Sí','no':'No','limited':'Limitada'}.get(tag[field],tag[field][:180])
            point.update(id=id,lat=geo['lat'],lon=geo['lon'],source=source,town=area['name'],area=area['area'],
                category=category,section='business' if category in ('food','shop','stay','service') else 'attractions',
                kind=point.get('kind',{'food':'Gastronomía','stay':'Alojamiento','shop':'Comercio','water':'Balneario','trail':'Sendero','service':'Servicio'}.get(category,'Atractivo')),
                facts=[[key,value] for key,value in facts.items()])
            places[id]=point
    return places

old=dict(manifest['files'])
with ThreadPoolExecutor(max_workers=2) as workers:
    data=list(workers.map(paint,('mina','nono','summit','valley','region')))
venues=venue_update()
for key,maps in data:
    zone=manifest['zones'][key]
    for style,(raw,image) in maps.items(): save(zone['maps'][style],raw)
    if key=='region':
        for z in manifest['zones'].values():
            if 'tile' not in z:continue
            row,col,n=z['tile']
            for style,(raw,im) in maps.items():
                w,h=im.size
                crop=im.crop((round(w*col/n),round(h*row/n),round(w*(col+1)/n),round(h*(row+1)/n)))
                sink=BytesIO();crop.save(sink,'WEBP',quality=90,method=5)
                save(z['maps'][style],sink.getvalue())
for zone in manifest['zones'].values():
    info={id:p for id,p in venues.items() if within_rectangle(p,zone['bounds'])}
    save(zone['index'],serialized(info))
if manifest['files']!=old:
    manifest['revision']=datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z')
    file.write_bytes(serialized(manifest))
    print('Published',manifest['revision'],len(venues))
else: print('No changed components')
