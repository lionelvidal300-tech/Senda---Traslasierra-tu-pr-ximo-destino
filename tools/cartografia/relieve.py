"""Prepare the shaded relief on its own, without flattening the street network."""
from pathlib import Path
import math
import io
from concurrent.futures import ThreadPoolExecutor
from urllib.request import urlopen
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter

west,south,east,north=-65.78,-32.42,-64.59,-31.31
z=9
tiles=1<<z

def mercator(lat):
    return (1-np.arcsinh(np.tan(np.radians(lat)))/np.pi)/2*tiles

def x(lon):
    return (lon+180)/360*tiles

def tile(pos):
    col,row=pos
    with urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{col}/{row}.png',timeout=15) as stream:
        img=np.array(Image.open(io.BytesIO(stream.read())).convert('RGB'),dtype='float32')
    return col,row,img[:,:,0]*256+img[:,:,1]+img[:,:,2]/256-32768

left,right=math.floor(x(west)),math.floor(x(east))
top,bottom=math.floor(mercator(north)),math.floor(mercator(south))
matrix=np.zeros(((bottom-top+1)*256,(right-left+1)*256),dtype='float32')
with ThreadPoolExecutor(max_workers=8) as workers:
    for col,row,elevation in workers.map(tile,((c,r) for r in range(top,bottom+1) for c in range(left,right+1))):
        matrix[(row-top)*256:(row-top+1)*256,(col-left)*256:(col-left+1)*256]=elevation

width,height=1560,1540
xs,ys=np.meshgrid((x(np.linspace(west,east,width))-left)*256,(mercator(np.linspace(north,south,height))-top)*256)
dem=map_coordinates(matrix,(ys,xs),order=1)
dy,dx=np.gradient(gaussian_filter(dem,1.5))
blend=np.clip((dem-690)/2200,0,1)
warm=np.array([245,239,218]);green=np.array([175,205,159])
rgb=warm[None,None,:]*(1-blend[:,:,None])+green[None,None,:]*blend[:,:,None]
shade=np.tanh(-(dx*.63+dy*.78)*.18)*20
rgb+=shade[:,:,None]
contour=np.minimum(dem%150,150-dem%150)
rgb-=np.exp(-contour*contour/21)[:,:,None]*4
target=Path(__file__).resolve().parent.parent/'shared/assets/relieve-hd.webp'
Image.fromarray(np.uint8(np.clip(rgb,0,255))).save(target,'WEBP',quality=82,method=5)
print(target,target.stat().st_size)

# Small signed-metre grid used on-device for indicative elevation and slope.
width,height=260,248
xs,ys=np.meshgrid((x(np.linspace(west,east,width))-left)*256,(mercator(np.linspace(north,south,height))-top)*256)
grid=map_coordinates(matrix,(ys,xs),order=1)
target.with_name('elevacion.bin').write_bytes(np.rint(grid).astype('>i2').tobytes())
