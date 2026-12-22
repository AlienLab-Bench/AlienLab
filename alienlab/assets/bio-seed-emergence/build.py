"""CL original seedling meshes, CC0-1.0; metre units, z up.

Shoot/root x is a unit length whose axis is
scaled by the scene; transverse dimensions are physical millimetres.
"""
from pathlib import Path
import numpy as np
import trimesh


def tube(points, radii, sides=8):
    vertices=[]
    for p,r in zip(points,radii):
        for a in np.linspace(0,2*np.pi,sides,endpoint=False):
            vertices.append(p+np.array([0,r*np.cos(a),r*np.sin(a)]))
    faces=[]
    for i in range(len(points)-1):
        for j in range(sides):
            a=i*sides+j;b=i*sides+(j+1)%sides
            faces.extend([[a,b,b+sides],[a,b+sides,a+sides]])
    faces.extend([[0,j+1,j] for j in range(1,sides-1)])
    last=(len(points)-1)*sides
    faces.extend([[last,last+j,last+j+1] for j in range(1,sides-1)])
    return trimesh.Trimesh(vertices,faces,process=False)


def stem(root=False,variant=0):
    t=np.linspace(0,1,29)
    sign=-1 if root else 1
    curve=(.0011 if root else .0018)*np.sin(t*np.pi*(2+variant*.3))
    points=np.column_stack((sign*t,curve,np.full_like(t,.0017 if root else .0023)))
    radii=(.00125 if root else .0017)*(1-.64*t)
    radii[-1]=.00004
    parts=[tube(points,radii)]
    if root:
        for j,v in enumerate((.19,.33,.46,.59,.72,.82)):
            side=1 if j%2 else -1
            ts=np.linspace(0,1,7)
            y0=float(np.interp(v,t,curve))
            points=np.column_stack((-v-.055*ts,y0+side*(.009-.004*v)*ts,.0014+np.zeros_like(ts)))
            parts.append(tube(points,.00040*(1-.94*ts),6))
    return trimesh.util.concatenate(parts)


def leaf():
    # Petiole is at (0,0); the blade extends backwards and sideways, so its
    # terminal edge never exaggerates the shoot's measured x extent.
    vertices=[]
    n=14
    for t in np.linspace(0,1,n):
        width=.009*np.sin(np.pi*t)**.7
        for v in (-1,0,1):
            vertices.append([-.022*t,v*width,.001+.0025*np.sin(np.pi*t)*(1-abs(v)*.55)])
    faces=[]
    for i in range(n-1):
        for j in range(2):
            a=i*3+j;faces.extend([[a,a+1,a+4],[a,a+4,a+3]])
    return trimesh.Trimesh(vertices,faces,process=False)


if __name__=='__main__':
    folder=Path(__file__).parent
    for i in range(3):
        stem(False,i).export(folder/f'shoot_{i}.glb')
        stem(True,i).export(folder/f'root_{i}.glb')
    kernel=trimesh.creation.icosphere(subdivisions=3,radius=1)
    kernel.apply_scale([.005,.004,.0025]);kernel.apply_translation([0,0,.0025])
    kernel.export(folder/'seed_kernel.glb')
    leaf().export(folder/'leaf.glb')
