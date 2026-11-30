"""Compile SENDA vectors, a topological route graph and an audit from a Geofabrik PBF.

Python dependencies: osmium, shapely. The optional IGN GeoJSON is used only in
the comparison. The renderer and route graph are derived from OpenStreetMap.
"""
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
import argparse
import csv
import gzip
import json
import math
import osmium
from shapely.geometry import LineString, Point, shape
from shapely.strtree import STRtree

BOX = (-65.78, -32.42, -64.59, -31.31)
WALK, BIKE, CAR, MOTO = 1, 2, 4, 8
MOTOR = CAR | MOTO
ALL = WALK | BIKE | MOTOR
ROAD = {
    'motorway': (3, MOTOR, 100), 'motorway_link': (3, MOTOR, 45),
    'trunk': (3, MOTOR, 80), 'trunk_link': (3, MOTOR, 38),
    'primary': (3, ALL, 65), 'primary_link': (3, ALL, 38),
    'secondary': (2, ALL, 55), 'secondary_link': (2, ALL, 32),
    'tertiary': (2, ALL, 43), 'tertiary_link': (2, ALL, 30),
    'unclassified': (1, ALL, 35), 'residential': (1, ALL, 26),
    'living_street': (1, ALL, 15), 'service': (1, ALL, 17),
    'road': (1, 0, 12), 'track': (0, WALK | BIKE, 12),
    'pedestrian': (0, WALK, 5), 'path': (0, WALK, 5),
    'cycleway': (0, WALK | BIKE, 17), 'footway': (0, WALK, 5),
    'steps': (0, WALK, 3), 'bridleway': (0, WALK, 4),
    'construction': (0, 0, 1), 'proposed': (0, 0, 1),
}
PLACES = {'city': 3, 'town': 3, 'village': 2, 'hamlet': 1, 'suburb': 1, 'isolated_dwelling': 0}
WATER = {'river': 1, 'canal': 1, 'stream': 0, 'ditch': 0, 'drain': 0}
RESTRICTED = {'no', 'private', 'customers', 'permit', 'agricultural', 'forestry'}
PERMITTED = {'yes', 'designated', 'permissive', 'official'}


def unpack_node(node):
    return round(node.location.lon * 1e6), round(node.location.lat * 1e6)


def inside(p, pad=0):
    x,y=p
    return BOX[0]*1e6-pad <= x <= BOX[2]*1e6+pad and BOX[1]*1e6-pad <= y <= BOX[3]*1e6+pad


def distance(a,b):
    mid=math.radians((a[1]+b[1])/2e6)
    return math.hypot((b[0]-a[0])*math.cos(mid),b[1]-a[1])*.111195


def segments(nodes, known):
    result=[]
    current=[]
    for node in nodes:
        if node in known:
            current.append(node)
        elif current:
            if len(current)>1:
                result.append(current)
            current=[]
    if len(current)>1:
        result.append(current)
    return result


def split_by_direction(tags, mask):
    out=back=mask
    oneway=tags.get('oneway','')
    if oneway in ('yes','true','1','-1') or tags.get('junction') in ('roundabout','circular'):
        limited=MOTOR|BIKE
        if tags.get('oneway:bicycle')=='no' or tags.get('cycleway','').startswith('opposite'):
            limited &= ~BIKE
        if tags.get('oneway:motorcycle')=='no':
            limited &= ~MOTO
        if oneway=='-1':
            out &= ~limited
        else:
            back &= ~limited
    for mode, tag in ((WALK,'foot'),(BIKE,'bicycle'),(CAR,'motorcar'),(MOTO,'motorcycle')):
        if tags.get(tag+':forward') in RESTRICTED:
            out &= ~mode
        if tags.get(tag+':backward') in RESTRICTED:
            back &= ~mode
    return out,back


def permissions(tags, fallback):
    value=fallback
    for keys,mask in ((('access',),ALL),(('vehicle',),BIKE|MOTOR),(('motor_vehicle',),MOTOR),
                      (('motorcar',),CAR),(('motorcycle',),MOTO),(('foot',),WALK),(('bicycle',),BIKE)):
        for key in keys:
            if tags.get(key) in RESTRICTED:
                value &= ~mask
            elif key!='access' and tags.get(key) in PERMITTED:
                value |= mask
    return value


def metro_line(points):
    # A local linear projection is sufficient for comparison across this small AOI.
    return LineString([(x * .0943, y * .1112) for x,y in points])


def comparison(ign_file):
    if not ign_file:
        return None
    data=json.loads(ign_file.read_text())
    lines=[]
    for feature in data.get('features',[]):
        if not feature.get('geometry'):
            continue
        record=shape(feature['geometry'])
        for part in (record.geoms if record.geom_type=='MultiLineString' else [record]):
            if part.geom_type=='LineString' and len(part.coords)>=2:
                lines.append(metro_line([(x*1e6,y*1e6) for x,y,*_ in part.coords]))
    return STRtree(lines) if lines else None


def gap(tree, points):
    if tree is None:
        return ''
    line=metro_line(points)
    if line.length<10:
        return ''
    values=[]
    for factor in (.20,.50,.80):
        pin=line.interpolate(factor,normalized=True)
        index=tree.nearest(pin)
        values.append(tree.geometries[index].distance(pin))
    return round(sorted(values)[1])


def flat(points):
    return [v for p in points for v in p]


def dump(path, data):
    path.write_text(json.dumps(data,separators=(',',':'),ensure_ascii=False)+'\n')


def run(source, output, audit, stamp, ign):
    output.mkdir(parents=True,exist_ok=True)
    audit.mkdir(parents=True,exist_ok=True)
    nodes={}
    blocked={}
    labels=[]
    safe=[]
    for node in osmium.FileProcessor(source,osmium.osm.NODE):
        if not node.location.valid():
            continue
        p=unpack_node(node)
        if not inside(p,27000):
            continue
        nodes[node.id]=p
        t=node.tags
        place=t.get('place','')
        name=t.get('name','')
        if inside(p) and place in PLACES and name and PLACES[place]>0:
            labels.append([name,PLACES[place],*p])
        amenity=t.get('amenity','')
        tourism=t.get('tourism','')
        if inside(p) and (amenity in ('police','fire_station','hospital') or tourism=='alpine_hut' or t.get('emergency','')=='mountain_rescue'):
            kind=amenity if amenity in ('police','fire_station','hospital') else 'alpine_hut' if tourism=='alpine_hut' else 'mountain_rescue'
            safe.append([name[:120],kind,*p])
        if t.get('barrier','') in ('gate','lift_gate','bollard','block','jersey_barrier','cycle_barrier','fence'):
            flag=WALK|BIKE if t.get('barrier') in ('bollard','block','jersey_barrier') else ALL
            if t.get('locked','')=='yes':
                flag=0
            blocked[node.id]=permissions(t,flag)
    roads=[]
    waters=[]
    land=[]
    provenance=[]
    graph_nodes=[]
    names=['']
    name_ids={'':0}
    edges=[]
    vertex_ids={}
    ways_in_graph=set()
    valid_restrictions=[]
    n_turn=0
    other_turn=0
    stats=Counter()
    ign_tree=comparison(ign)

    def name_id(value):
        if value not in name_ids:
            name_ids[value]=len(names)
            names.append(value)
        return name_ids[value]

    def vertex(node):
        if node not in vertex_ids:
            vertex_ids[node]=len(graph_nodes)
            x,y=nodes[node]
            graph_nodes.append([y,x])
        return vertex_ids[node]

    for obj in osmium.FileProcessor(source,osmium.osm.WAY|osmium.osm.RELATION):
        t=obj.tags
        if isinstance(obj,osmium.osm.Relation):
            if t.get('type','').startswith('restriction'):
                via=[m.ref for m in obj.members if m.role=='via' and m.type=='n' and m.ref in nodes]
                if via:
                    src=[m.ref for m in obj.members if m.role=='from' and m.type=='w']
                    dst=[m.ref for m in obj.members if m.role=='to' and m.type=='w']
                    for tag,mask in (('restriction',MOTOR),('restriction:motorcar',CAR),
                                      ('restriction:motorcycle',MOTO),('restriction:bicycle',BIKE)):
                        value=t.get(tag,'')
                        if not value:
                            continue
                        for mode,label in ((CAR,'motorcar'),(MOTO,'motorcycle'),(BIKE,'bicycle')):
                            if label in t.get('except','').split(';'):
                                mask &= ~mode
                        if len(src)==len(dst)==len(via)==1 and mask and value.startswith(('no_','only_')):
                            valid_restrictions.append([via[0],src[0],dst[0],int(value.startswith('only_')),mask])
                        else:
                            other_turn+=1
            continue
        hw=t.get('highway','')
        river=t.get('waterway','')
        nature=t.get('natural','')
        uses=t.get('landuse','')
        leisure=t.get('leisure','')
        building=t.get('building','')
        name=(t.get('name','') or t.get('ref',''))[:100]
        water_area=nature=='water' or river=='riverbank' or uses=='reservoir'
        green=nature in ('wood','scrub','grassland') or uses in ('forest','grass','meadow','recreation_ground') or leisure in ('park','garden','nature_reserve')
        urban=uses in ('residential','commercial','retail','industrial')
        if not(hw in ROAD or river in WATER or water_area or green or urban or building):
            continue
        node_ids=[node.ref for node in obj.nodes]
        if not node_ids or not any(node in nodes for node in node_ids):
            continue
        runs=segments(node_ids,nodes)
        if not runs:
            continue
        missing=len(node_ids)-sum(map(len,runs))
        for run in runs:
            points=[nodes[n] for n in run]
            if not any(inside(x,2500) for x in points):
                continue
            closed=len(run)>=4 and run[0]==run[-1] and len(set(run))>=3
            clean=[]
            for n,p in zip(run,points):
                if not clean or p!=clean[-1][1]:
                    clean.append((n,p))
            if len(clean)<2:
                stats['degenerate']+=1
                continue
            if hw in ROAD:
                rank,access,speed=ROAD[hw]
                active=hw not in ('construction','proposed') and t.get('access','')!='no'
                access=permissions(t,access) if active else 0
                if t.get('ford','') in ('yes','stepping_stones') or t.get('highway','')=='ford':
                    access=0
                if t.get('area','')=='yes':
                    access=0
                if t.get('surface','') in ('ground','dirt','unpaved','gravel','mud','sand','compacted'):
                    speed=min(speed,25)
                maxspeed=t.get('maxspeed','')
                if maxspeed.isdigit():
                    speed=min(speed,max(5,int(maxspeed)))
                out,back=split_by_direction(t,access)
                flags=(1 if t.get('bridge','') not in ('','no') else 0)|(2 if t.get('tunnel','') not in ('','no') else 0)|(4 if not access else 0)
                roads.append([obj.id,rank,name_id(name),flags,*flat(p for _,p in clean)])
                length=0
                counts=0
                for (a,pa),(b,pb) in zip(zip(run,points),zip(run[1:],points[1:])):
                    if pa==pb:
                        stats['duplicates']+=1
                        continue
                    length+=distance(pa,pb)
                    direct=out & blocked.get(a,ALL) & blocked.get(b,ALL)
                    reverse=back & blocked.get(a,ALL) & blocked.get(b,ALL)
                    if not(direct or reverse):
                        continue
                    if not(inside(pa,10000) and inside(pb,10000)):
                        continue
                    edges.append([vertex(a),vertex(b),direct,reverse,speed,name_id(name),obj.id])
                    ways_in_graph.add(obj.id)
                    counts+=1
                candidates=gap(ign_tree,points) if rank>=2 and active else ''
                provenance.append([obj.id,name,hw,round(length),len(points)-1,counts,missing,
                                   candidates,'revisar_ign' if isinstance(candidates,int) and candidates>95 else ''])
            if closed and water_area:
                waters.append([2,name_id(name),*flat(points)])
            elif river in WATER:
                waters.append([WATER[river],name_id(name),*flat(p for _,p in clean)])
            if closed and (green or urban or building):
                # Detailed buildings are retained around the towns usually navigated at street zoom.
                is_local=any(-65.31 <= p[0]/1e6 <= -64.89 and -32.15 <= p[1]/1e6 <= -31.59 for p in points)
                if green or urban or is_local:
                    cover=11 if nature=='scrub' else 12 if nature=='grassland' or uses in ('grass','meadow','recreation_ground') else 0
                    land.append([cover if green else 1 if urban else 2,*flat(points)])
    restrictions=[]
    for via,src,dst,only,mask in valid_restrictions:
        if via in vertex_ids and src in ways_in_graph and dst in ways_in_graph:
            restrictions.append([vertex_ids[via],src,dst,only,mask])
            n_turn+=1
    if len(roads)<5000 or len(edges)<30000:
        raise RuntimeError('El recorte tiene muy pocos datos para una distribución')
    geometry={'schema':1,'date':stamp,'box':BOX,'names':names,'roads':roads,'water':waters,'land':land,'labels':labels,'rescue':safe,
              'audit':sorted({r[0] for r in provenance if r[8]=='revisar_ign'})}
    dump(output/'cartografia.json',geometry)
    dump(output/'rutas.json',{'nodes':graph_nodes,'names':names,'edges':edges,'turns':restrictions,'date':stamp})
    with gzip.open(audit/'tramos-0.8.csv.gz','wt',encoding='utf-8',newline='') as handle:
        w=csv.writer(handle)
        w.writerow(['osm_way','nombre','highway','metros','segmentos','segmentos_en_grafo','nodos_fuera_del_recorte','mediana_distancia_a_ign_m','observacion','estado'])
        w.writerows([*r,'desvio' if r[8]=='revisar_ign' else 'ok' if isinstance(r[7],int) else 'pendiente_terreno'] for r in provenance)
    summary={
        'fecha_snapshot_osm':stamp,'bbox_lon_lat':BOX,'vias_osm_distintas':len({r[0] for r in provenance}),
        'partes_viales_auditadas':len(provenance),'segmentos_geometricos':sum(r[4] for r in provenance),
        'conexiones_en_grafo':len(edges),'nodos_en_grafo':len(graph_nodes),'giros_osm_por_nodo':n_turn,
        'relaciones_de_giro_no_aplicadas':other_turn,'partes_hidrograficas':len(waters),
        'superficies':len(land),'referencias_de_asistencia':len(safe), 'localidades_rotuladas':len(labels),
        'partes_viales_cruzadas_con_ign':sum(isinstance(r[7],int) for r in provenance),
        'distancia_ign_mayor_95_m':sum(r[8]=='revisar_ign' for r in provenance),
        'segmentos_colapsados_ignorados':stats['duplicates'],
        'validacion':'Automática sobre fuentes cartográficas. El estado del camino requiere verificación en terreno.'
    }
    dump(audit/'resumen-0.8.json',summary)
    print(json.dumps(summary,ensure_ascii=False,indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pbf',type=Path);parser.add_argument('salida',type=Path);parser.add_argument('auditoria',type=Path)
    parser.add_argument('--fecha');parser.add_argument('--ign-vial',type=Path)
    args=parser.parse_args()
    with osmium.io.Reader(args.pbf) as reader:
        orig=reader.header().get('osmosis_replication_timestamp')
    stamp=args.fecha or orig
    if not stamp:
        raise SystemExit('Indicá la fecha del extracto con --fecha.')
    run(args.pbf,args.salida,args.auditoria,stamp,args.ign_vial)
