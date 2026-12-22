"""Titration vessels: original CC0 geometry; clamp derived from MilkAndBanana CC0."""
from pathlib import Path
import numpy as np
import trimesh
from alienlab.kit import lathe_mesh

folder = Path(__file__).parent

def vessel(profile, name):
    """Subdivide glass walls so smooth vertex normals preserve straight sides."""
    points=[]
    for a,b in zip(profile,profile[1:]):
        n=max(1,int(np.linalg.norm(np.subtract(b,a))/.002))
        points.extend(np.linspace(a,b,n,endpoint=False))
    points.append(profile[-1])
    lathe_mesh(points).export(folder/name)

r,h,w=.043,.14,.0012
outer=[(r,0),(r,.0035),(r,.025),(.33*r,.1008),(.33*r,h)]
inner=[(x-w,max(w,z)) for x,z in reversed(outer)]
vessel([(0,0),*outer,*inner,(0,w)],'flask.glb')
r,h,w=.0069,.47,.00085
vessel([(0,0),(r,0),(r,h),(r-w,h),(r-w,w),(0,w)],'burette.glb')
r,h,w=.010,.135,.0008
outer=[(r*np.sin(a),r*(1-np.cos(a))) for a in np.linspace(0,np.pi/2,18)]
inner=[((r-w)*np.sin(a),r-(r-w)*np.cos(a)) for a in np.linspace(np.pi/2,0,18)]
vessel([*outer,(r,h),(r-w,h),*inner],'test_tube.glb')
lathe_mesh([(.00604,0),*[(r,.0007+.0013*(r/.00604)**4)
    for r in np.linspace(.00604,0,32)]]).export(folder/'burette_meniscus.glb')
clamp=trimesh.load(folder.parent/'tube_clamp.glb',force='mesh')
clamp.apply_scale(.5)
clamp.export(folder/'clamp.glb')
