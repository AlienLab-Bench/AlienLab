"""Original tapered root meshes, CL project, CC0-1.0. Coordinates in metres."""
from pathlib import Path
import numpy as np
import trimesh

DEST=Path(__file__).parent

def branch(points,radii):
    points=np.asarray(points,float)
    vertices=[]
    for i,(p,r) in enumerate(zip(points,radii)):
        d=points[min(i+1,len(points)-1)]-points[max(i-1,0)]
        d/=np.linalg.norm(d)
        u=np.cross(d,[0,0,1]);u/=np.linalg.norm(u)
        v=np.cross(d,u)
        for a in np.linspace(0,2*np.pi,12,endpoint=False):
            vertices.append(p+r*(np.cos(a)*u+np.sin(a)*v))
    faces=[]
    for i in range(len(points)-1):
        for j in range(12):
            a=i*12+j;b=i*12+(j+1)%12;c=b+12;d=a+12
            faces.extend([(a,b,c),(a,c,d)])
    return trimesh.Trimesh(vertices,faces,process=True)

base=branch([(0,.064,.004),(.003,.048,.004),(-.002,.031,.004),(.001,.014,.004)], [.0024,.0022,.0019,.0017])
tip=branch([(.001,.014,.004),(.003,-.005,.004),(-.001,-.026,.004),(.002,-.047,.004),(-.004,-.063,.004)], [.0017,.0016,.0012,.0008,.00015])
rng=np.random.default_rng(410)
branches=[]
for i,y in enumerate(np.linspace(.04,-.035,8)):
    for side in (-1,1):
        length=rng.uniform(.022,.044)*(1-.35*i/8)
        start=np.array([.001,y,.004])
        middle=start+[side*length*.55,-length*.17,0]
        end=start+[side*length,-length*.7,0]
        branches.append(branch([start,middle,end],[.001,.0006,.0001]))
        fork=middle+[side*length*.3,-length*.4,0]
        branches.append(branch([middle,fork],[.00045,.00006]))
for name,mesh in [('root_base',base),('root_tip',tip),('root_lateral',trimesh.util.concatenate(branches))]:
    mesh.export(DEST/(name+'.glb'))
