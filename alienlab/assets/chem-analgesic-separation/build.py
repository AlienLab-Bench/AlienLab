"""CC0 open apparatus normalization and original analgesic specimen meshes."""
from pathlib import Path
import math
import numpy as np
import trimesh

HERE=Path(__file__).resolve().parent
SOURCE=HERE.parents[2]/'build/framework3d/lab_assets/Lab Assets/GLB'
for source,name,height in (
    ('Funnels/funnel_seperatory_funnel.glb','separatory_funnel.glb',.28),
    ('Machines/machine_hot_plate.glb','hot_plate.glb',.055),
    ('Dishes/dish_watch_glass.glb','watch_glass.glb',.008),
):
    mesh=trimesh.load(SOURCE/source,force='mesh')
    mesh.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2,[1,0,0]))
    mesh.apply_scale(height/mesh.extents[2])
    bounds=mesh.bounds
    mesh.apply_translation([-bounds[:,0].mean(),-bounds[:,1].mean(),-bounds[0,2]])
    mesh.export(HERE/name)
# A thin uneven iodine spot deposited on a silica surface, in the x-z plane.
rng=np.random.default_rng(31415)
a=np.linspace(0,2*np.pi,65)[:-1]
r=.0084*(1+.045*np.sin(3*a)+.025*np.cos(7*a))
v=np.column_stack([r*np.cos(a),np.zeros(len(a)),r*np.sin(a)])
v=np.vstack([[0,0,0],v])
f=np.array([[0,i+1,(i+1)%len(a)+1] for i in range(len(a))])
trimesh.Trimesh(v,f,process=False).export(HERE/'tlc_spot.glb')
# Fine, irregular white solid mounds: actual scene geometry, not a camera overlay.
parts=[]
for i in range(27):
    theta=rng.uniform(0,2*np.pi); radius=.012*np.sqrt(rng.uniform())
    m=trimesh.creation.icosphere(subdivisions=1,radius=rng.uniform(.0015,.0032))
    m.vertices*=np.array([1,.75,.45])
    m.apply_translation([radius*np.cos(theta),radius*np.sin(theta),.0018])
    parts.append(m)
trimesh.util.concatenate(parts).export(HERE/'crystal_mound.glb')
