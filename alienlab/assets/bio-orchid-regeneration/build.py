"""Original CC0-1.0 orchid state meshes, metres, z up. No borrowed plant geometry."""
from pathlib import Path
import numpy as np
import trimesh

ROOT=Path(__file__).resolve().parent


def save(mesh,name):
    mesh.export(ROOT/name)


for variant in range(3):
    m=trimesh.creation.icosphere(subdivisions=3,radius=1)
    v=m.vertices
    noise=1+.045*np.sin(v[:,0]*13+variant)+.035*np.cos(v[:,1]*17+variant)
    v[:]*=noise[:,None]
    v[:]*=np.array([.0021,.0019,.0017])*(1+.07*(variant-1))
    v[:,2]+=.0017
    save(m,f'protocorm_{variant}.glb')

seed=trimesh.creation.icosphere(subdivisions=2,radius=1)
seed.vertices*=np.array([.00075,.00025,.0002]);seed.vertices[:,2]+=.0002
save(seed,'seed.glb')

# A gently curved, lanceolate orchid leaf; its thick centre catches real light.
verts=[]
faces=[]
steps=20
for i,t in enumerate(np.linspace(0,1,steps+1)):
    half=.0025*np.sin(np.pi*t)**.75
    y=.011*t
    for side in (-1,0,1):
        verts.append((side*half,y,.0012*np.sin(np.pi*t)+(.00045 if side==0 else 0)))
for i in range(steps):
    for j in range(2):
        a=3*i+j;b=a+1;c=a+3;d=a+4
        faces.extend([(a,b,c),(b,d,c)])
offset=len(verts)
verts.extend([(x,y,z-.00016) for x,y,z in list(verts)])
faces.extend([(c+offset,b+offset,a+offset) for a,b,c in list(faces)])
for side in (0,2):
    for i in range(steps):
        a=3*i+side;b=a+3
        faces.extend([(a,b,a+offset),(b,b+offset,a+offset)])
leaf=trimesh.Trimesh(vertices=verts,faces=faces,process=True)
save(leaf,'leaf.glb')

# An opened protocorm cortex and a truly three-dimensional apical dome.
ring=trimesh.creation.annulus(r_min=.0010,r_max=.0022,height=.0006,sections=32)
angles=np.arctan2(ring.vertices[:,1],ring.vertices[:,0])
ring.vertices[:,:2]*=(1+.055*np.sin(angles*5)+.035*np.cos(angles*7))[:,None]
ring.vertices[:,2]+=.0003
save(ring,'section_cortex.glb')
dome=trimesh.creation.icosphere(subdivisions=2,radius=1)
dome.vertices*=np.array([.0008,.00075,.00075]);dome.vertices[:,2]+=.0006
save(dome,'meristem.glb')

# Unit-height seedling geometry, rescaled in the scene to the actual height.
stem=trimesh.creation.cylinder(radius=.00038,height=.01,sections=16)
stem.vertices[:,2]+=.005
save(stem,'stem_10mm.glb')
(ROOT/'LICENSE.txt').write_text('Original procedural plant meshes and generator: CL project, 2026.\nCC0 1.0 Universal: https://creativecommons.org/publicdomain/zero/1.0/\nNo third-party plant geometry or image textures.\n')
