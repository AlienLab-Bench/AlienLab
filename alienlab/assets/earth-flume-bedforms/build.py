"""Original CC0 sand textures and metre-scale granular-bed meshes."""
from pathlib import Path
import numpy as np
import trimesh
from PIL import Image

out=Path(__file__).parent
rng=np.random.default_rng(411)
a=np.clip(rng.normal(0,13,(512,2048,1))+np.array([174,146,101]),0,255).astype('uint8')
Image.fromarray(a).save(out/'sand.png')
for name,ripple in [('flat_bed',False),('rippled_bed',True)]:
    x=np.linspace(-.44,.44,221)
    y=np.linspace(-.09,.09,31)
    xx,yy=np.meshgrid(x,y)
    zz=(.006*np.cos(2*np.pi*(xx+.16)/.16) if ripple else np.zeros_like(xx))
    zz+=rng.uniform(-.00045,.00045,xx.shape)
    vertices=np.column_stack((xx.ravel(),yy.ravel(),zz.ravel()))
    faces=[]
    for j in range(len(y)-1):
        for i in range(len(x)-1):
            k=j*len(x)+i
            faces.extend([(k,k+1,k+len(x)),(k+1,k+len(x)+1,k+len(x))])
    uv=np.column_stack(((xx.ravel()+.44)/.88,(yy.ravel()+.09)/.18))
    mesh=trimesh.Trimesh(vertices,faces,process=False)
    mesh.visual=trimesh.visual.TextureVisuals(uv=uv,image=Image.open(out/'sand.png'))
    mesh.export(out/(name+'.glb'))
