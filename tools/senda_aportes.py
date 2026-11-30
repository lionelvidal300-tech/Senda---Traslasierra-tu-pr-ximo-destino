import base64
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import subprocess
import time
from urllib.error import HTTPError
from urllib.request import Request, urlopen

ROOT = os.environ['GITHUB_REPOSITORY']
TAG = 'senda-aporte'
SERVER = 'https://senda-grupos.espacio-de-t-4170.chatgpt.site'
TYPES = {'blocked':'Camino cortado', 'missing':'Camino faltante', 'incorrect':'Cartografía por corregir'}
ORIGINS = {'usuario':'Usuario', 'relevamiento propio':'Relevamiento propio', 'corrección automática':'Corrección automática'}


def command(*args, **opts):
    return subprocess.run(args, check=True, text=True, capture_output=True, **opts).stdout


def gh(*args, **opts):
    return command('gh', *args, **opts)


def reviewed(issue, decision):
    if not issue.isdigit():
        raise ValueError('Elegí un número de aporte válido.')
    item = json.loads(gh('issue','view',issue,'--repo',ROOT,'--json','body,labels,state'))
    if item['state'] != 'OPEN' or TAG not in {x['name'] for x in item['labels']}:
        raise ValueError('El número corresponde a otro asunto o ya fue revisado.')
    contents = re.search(r'<!-- senda-data\n(.*?)\n-->', item['body'], flags=re.S)
    if not contents:
        raise ValueError('Faltan los datos geográficos del aporte.')
    source = json.loads(contents.group(1))
    if not re.fullmatch('[a-f0-9]{32}', source['id']) or source['kind'] not in TYPES:
        raise ValueError('El aporte no tiene el formato conocido.')
    if decision == 'publicar':
        branch = 'mapas-offline'
        command('git','fetch','origin',branch)
        command('git','checkout','--detach','FETCH_HEAD')
        target = Path('avisos/caminos.json')
        target.parent.mkdir(parents=True,exist_ok=True)
        now = round(time.time()*1000)
        data = json.loads(target.read_text()) if target.exists() else {'schema':1,'paths':[]}
        points = source['points']
        if not 1<=len(points)<=175 or any(len(p)!=2 or not -32.42<=p[0]<=-31.31 or not -65.78<=p[1]<=-64.59 for p in points):
            raise ValueError('Coordenadas fuera de la región.')
        data['paths'] = [p for p in data['paths'] if p['id']!=source['id'] and p.get('expires',now+1)>now]
        origin=source.get('origen','usuario')
        if origin not in ORIGINS:
            raise ValueError('El origen no corresponde a un valor admitido.')
        checked=datetime.fromtimestamp(now/1000,tz=timezone.utc).isoformat(timespec='seconds')
        data['paths'].append({**{k:source[k] for k in ('id','kind','points')},
                              'origen':origin,'fecha_verificacion':checked})
        if source['kind']=='blocked':
            data['paths'][-1]['expires']=now+7*24*3600*1000
        target.write_text(json.dumps(data,separators=(',',':'),ensure_ascii=False)+'\n')
        command('git','config','user.name','github-actions[bot]')
        command('git','config','user.email','41898282+github-actions[bot]@users.noreply.github.com')
        command('git','add',str(target))
        command('git','commit','-m','Publicar aporte vial aprobado #'+issue)
        command('git','pull','--rebase','origin',branch)
        command('git','push','origin','HEAD:'+branch)
        gh('issue','comment',issue,'--repo',ROOT,'--body-file','-',
           input=f'Publicado. **Origen** {ORIGINS[origin]} · **Verificación** {checked}.')
    gh('issue','close',issue,'--repo',ROOT)
    print('Revisión procesada',issue,decision)


def import_reports():
    oidc=Request(os.environ['ACTIONS_ID_TOKEN_REQUEST_URL']+'&audience=senda-map-review',
                 headers={'Authorization':'Bearer '+os.environ['ACTIONS_ID_TOKEN_REQUEST_TOKEN']})
    with urlopen(oidc,timeout=15) as signed:
        key=json.load(signed)['value']
    request=Request(SERVER+'/field/review?after='+str(round(time.time()*1000)-7*86400000),
                    headers={'Authorization':'Bearer '+key,'User-Agent':'SENDA/0.8'})
    try:
        with urlopen(request,timeout=25) as stream:
            reports=json.load(stream)['reports']
    except HTTPError as error:
        payload=key.split('.')[1]
        claims=json.loads(base64.urlsafe_b64decode(payload+'='*(-len(payload)%4)))
        print('Identidad del workflow:', {k:claims.get(k) for k in ('iss','aud','sub','repository','ref','workflow_ref')})
        print('Respuesta de la bandeja:', error.read(500).decode(errors='replace'))
        raise
    gh('label','create',TAG,'--repo',ROOT,'--force','--description','Aporte de cartografía para revisar', '--color','C5DE74')
    all_issues=json.loads(gh('issue','list','--repo',ROOT,'--state','all','--label',TAG,'--limit','1000','--json','title'))
    all_keys={x['title'].rsplit(' · ',1)[-1] for x in all_issues}
    for item in reports:
        if item['id'] in all_keys:
            continue
        # Never turn user-supplied prose into a mention or a command.
        note=re.sub(r'[@<>`]', '', item['note']).strip()
        geometry={'type':'Feature','geometry':{'type':'Point' if len(item['points'])==1 else 'LineString',
         'coordinates':[[lon,lat] for lat,lon in item['points']]},'properties':{'kind':item['kind']}}
        if len(item['points'])==1:
            geometry['geometry']['coordinates']=geometry['geometry']['coordinates'][0]
        origin=item.get('origen','usuario')
        if origin not in ORIGINS:
            origin='usuario'
        created=datetime.fromtimestamp(item['created']/1000,tz=timezone.utc).isoformat(timespec='seconds')
        data=json.dumps({**{k:item[k] for k in ('id','kind','points')},'origen':origin},separators=(',',':'),ensure_ascii=False)
        body=f'**Aporte pendiente de verificación**\n\n**Origen** {ORIGINS[origin]} · **Fecha de registro** {created}\n\n'+note+'\n\n'+'\x60\x60\x60geojson\n'+json.dumps(geometry)+'\n\x60\x60\x60\n\n<!-- senda-data\n'+data+'\n-->\n'
        gh('issue','create','--repo',ROOT,'--label',TAG,'--title',TYPES[item['kind']]+' · '+item['id'],'--body-file','-',input=body)
    print('Bandeja importada. La cartografía pública requiere revisión manual.')


if __name__=='__main__':
    decision=os.getenv('DECISION') or 'importar'
    if decision == 'importar':
        import_reports()
    else:
        reviewed(os.environ['ISSUE_NUMBER'],decision)
