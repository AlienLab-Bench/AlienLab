"""Original metre-scale fast-plant meshes. CL project, CC0-1.0."""
from pathlib import Path
import math
import numpy as np
import trimesh

OUT = Path(__file__).parent

def leaf_mesh(length=.052, width=.018):
    vertices=[]
    rows=33; cols=9
    for i in range(rows):
        t=i/(rows-1)
        half=width*(math.sin(math.pi*t)**.78)*(.96+.04*math.cos(16*math.pi*t)) + .00025
        for j in range(cols):
            u=2*j/(cols-1)-1
            vertices.append([u*half, t*length, .0019*math.sin(math.pi*t)*(1-u*u)+.0013*math.sin(2*math.pi*t)])
    faces=[]
    for i in range(rows-1):
        for j in range(cols-1):
            a=i*cols+j
            faces.extend([[a,a+1,a+cols],[a+1,a+cols+1,a+cols]])
    # Leaves are thin, real surfaces with an underside, not camera-facing cards.
    verts=np.array(vertices); vertices=np.vstack([verts,verts-[0,0,.00028]])
    n=len(verts); faces=faces+[[a+n,c+n,b+n] for a,b,c in faces]
    return trimesh.Trimesh(vertices,faces,process=False)

def pod_mesh():
    mesh=trimesh.creation.icosphere(subdivisions=2,radius=1)
    mesh.vertices*=np.array([.0026,.0026,.025])
    mesh.vertices[:,0]+=.0015*np.sin(mesh.vertices[:,2]/.025*math.pi)
    mesh.vertices[:,2]+=.025
    return mesh

if __name__=='__main__':
    leaf_mesh().export(OUT/'leaf.glb')
    for i,scale in enumerate((.94,1.,1.06)):
        leaf_mesh(length=.052*scale,width=.018*scale).export(OUT/f'leaf_{i}.glb')
    pod_mesh().export(OUT/'pod.glb')
