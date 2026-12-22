"""Convert MilkAndBanana's CC0 scale to metre-scale articulated components."""
from pathlib import Path
import numpy as np
import trimesh

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
SOURCE = ROOT / 'build/framework3d/lab_assets/Lab Assets/GLB/Misc/misc_scale.glb'
scene = trimesh.load(SOURCE)
rotation = trimesh.transformations.rotation_matrix(np.pi/2, [1, 0, 0])
meshes = {}
for node in scene.graph.nodes_geometry:
    matrix, name = scene.graph[node]
    mesh = scene.geometry[name].copy()
    mesh.apply_transform(matrix)
    mesh.apply_transform(rotation)
    mesh.apply_scale(.008)
    mesh.apply_translation([0, 0, .00987453461*8])
    meshes[node] = mesh
meshes['misc_scale'].export(OUT/'balance_base.glb')
pivot = np.array([0, 0, (.189292221+.0987453461)*.8])
beam = meshes['misc_scale_beam']; beam.apply_translation(-pivot)
beam.export(OUT/'balance_beam.glb')
pans = meshes['misc_scale_pan']
for side, sign in [('left', -1), ('right', 1)]:
    selected = np.flatnonzero(sign*pans.triangles_center[:,0] > 0)
    pan = pans.submesh([selected], append=True)
    x = sign*.193
    # Keep pans level as their suspension point rises or falls.
    pan.apply_translation([-x, 0, -pivot[2]])
    pan.export(OUT/f'balance_pan_{side}.glb')
# A small flat-faceted crystal used with seeded placement and colours.
crystal = trimesh.creation.icosphere(subdivisions=0, radius=1)
crystal.apply_scale([.0018,.0009,.0007])
crystal.apply_translation([0,0,.0007])
crystal.export(OUT/'crystal.glb')
print('pivot', pivot.tolist())
for name, mesh in meshes.items(): print(name, mesh.bounds.tolist())
rng=np.random.default_rng(217)
for filename,count,radius in [('crystal_pile.glb',110,.027),('vial_pile.glb',30,.007),('pan_pile.glb',28,.009)]:
    grains=[]
    for _ in range(count):
        mesh=crystal.copy()
        mesh.apply_scale(rng.uniform(.65,1.25))
        mesh.apply_transform(trimesh.transformations.rotation_matrix(rng.uniform(0,2*np.pi),[0,0,1]))
        r=radius*np.sqrt(rng.random());a=rng.uniform(0,2*np.pi)
        mesh.apply_translation([r*np.cos(a),r*np.sin(a),0])
        grains.append(mesh)
    trimesh.util.concatenate(grains).export(OUT/filename)
