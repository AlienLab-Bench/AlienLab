"""CL original geometry, CC0-1.0; metres, z-up, bottom at z=0."""
from pathlib import Path
import numpy as np
import trimesh
from scipy.ndimage import gaussian_filter
from alienlab.kit import lathe_mesh

HERE=Path(__file__).parent
# A long, narrow observation tube with an optically flat sediment heel and lip.
outer=[(.0068,z) for z in np.linspace(.001,.142,60)]
inner=[(.0060,z) for z in np.linspace(.142,.0012,60)]
tube=lathe_mesh([(0,0),(.0068,0),*outer,(.0072,.143),(.006,.143),*inner,(0,.0012)],segments=96)
tube.export(HERE/'observation_tube.glb')
# Irregular copper flakes and porous clusters use seeded, hand-built geometry.
rng=np.random.default_rng(19)
for name,subdiv in [('copper_flake',1),('porous_grain',2)]:
    m=trimesh.creation.icosphere(subdivisions=subdiv,radius=1)
    m.vertices *= rng.uniform(.75,1.2,(len(m.vertices),1))
    m.vertices *= (.001,.0008,.00035 if name=='copper_flake' else .0008)
    m.vertices[:,2]-=m.bounds[0,2]
    m.export(HERE/(name+'.glb'))
# Rough packed beds, with deep dimples for the aged porous phase.
for name,depth in [('settled_bed',.00018),('porous_bed',.00075)]:
    nz,nt=100,160
    theta=np.linspace(0,2*np.pi,nt,endpoint=False)
    heights=np.linspace(0,.024,nz)
    tt,zz=np.meshgrid(theta,heights)
    noise=gaussian_filter(rng.normal(size=(nz,nt)),sigma=(1.1,1.1),mode=('nearest','wrap'))
    noise/=noise.std()
    radial=.0055+depth*.22*noise
    for _ in range(48):
        a=rng.uniform(0,2*np.pi);h=rng.uniform(0,.024)
        da=np.angle(np.exp(1j*(tt-a)))
        radial-=depth*1.5*np.exp(-((da/.10)**2+((zz-h)/.00055)**2))
    vs=np.stack([radial*np.cos(tt),radial*np.sin(tt),zz],axis=-1).reshape(-1,3)
    faces=[]
    for j in range(nz-1):
        for i in range(nt):
            a=j*nt+i;b=j*nt+(i+1)%nt;c=b+nt;d=a+nt
            faces.extend([(a,b,c),(a,c,d)])
    vs=np.vstack([vs,(0,0,0),(0,0,.024)])
    for i in range(nt):
        faces.append((nz*nt,(i+1)%nt,i))
        faces.append((nz*nt+1,(nz-1)*nt+i,(nz-1)*nt+(i+1)%nt))
    trimesh.Trimesh(vs,faces,process=False).export(HERE/(name+'.glb'))
