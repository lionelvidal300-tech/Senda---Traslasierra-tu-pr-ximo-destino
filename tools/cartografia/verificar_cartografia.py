"""Verify every emitted road geometry, graph edge and supported turn rule."""
import argparse
from collections import defaultdict
from pathlib import Path
import json
import unicodedata

def normalized(name):
    return ''.join(c for c in unicodedata.normalize('NFD',name.lower()) if not unicodedata.combining(c))

def verify(root):
    base=json.loads((root/'cartografia.json').read_text())
    route=json.loads((root/'rutas.json').read_text())
    if base['date']!=route['date'] or base['names']!=route['names']:
        raise ValueError('La geometría y el grafo se generaron con fuentes distintas.')
    names=base['names']
    pairs=defaultdict(set)
    for way,kind,label,flags,*line in base['roads']:
        if not(way>0 and 0<=kind<=3 and 0<=label<len(names) and 0<=flags<=7):
            raise ValueError(f'Metadatos viales inválidos: {way}')
        if len(line)<4 or len(line)%2:
            raise ValueError(f'Geometría incompleta: {way}')
        points=list(zip(line[::2],line[1::2]))
        for a,b in zip(points,points[1:]):
            if a==b:
                raise ValueError(f'Punto repetido: {way}')
            if any(not (-66_100_000<=p[0]<=-64_200_000 and -32_800_000<=p[1]<=-31_000_000) for p in (a,b)):
                raise ValueError(f'Coordenada fuera de zona: {way}')
            pairs[way].add((a,b))
    nodes=[(x,y) for y,x in route['nodes']]
    connected=defaultdict(set)
    reviewed=0
    for a,b,out,back,limit,label,way in route['edges']:
        if not(0<=a<len(nodes) and 0<=b<len(nodes) and a!=b and 0<=out<=15 and 0<=back<=15
               and (out or back) and 1<=limit<=130 and 0<=label<len(names)):
            raise ValueError(f'Arista inválida: {way}')
        if (nodes[a],nodes[b]) not in pairs[way]:
            raise ValueError(f'Conexión fuera del trazado original: {way}')
        connected[a].add(way);connected[b].add(way)
        reviewed+=1
    for node,arriving,leaving,only,mask in route.get('turns',[]):
        if arriving not in connected[node] or leaving not in connected[node] or only not in (0,1) or not 1<=mask<=15:
            raise ValueError('Una restricción no corresponde a una intersección del mapa.')
    rivers={normalized(names[record[1]]) for record in base['water'] if record[0]>=1 and record[1]>0}
    for landmark in ('mina clavero','panaholma','sauces'):
        if not any(landmark in name for name in rivers):
            raise ValueError(f'Falta hidrografía de referencia: {landmark}')
    print(f'{len(pairs)} vías, {reviewed} enlaces y {len(route.get("turns",[]))} giros contrastados con la geometría de origen.')
    return reviewed

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('assets',type=Path)
    verify(cli.parse_args().assets)
