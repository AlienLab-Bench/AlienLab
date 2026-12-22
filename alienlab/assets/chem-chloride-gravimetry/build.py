"""Normalize MilkAndBanana CC0 lab assets to metres/z-up; add original solid grains."""
from pathlib import Path
import math
import numpy as np
import trimesh

HERE=Path(__file__).parent
SOURCE=HERE.parents[2]/'build/framework3d/lab_assets/Lab Assets/GLB'
ASSETS=(('Misc/misc_scale.glb','balance.glb',.28),
        ('Funnels/funnel_b_chner_funnel.glb','buchner_funnel.glb',.12),
        ('Dishes/dish_watch_glass.glb','watch_glass.glb',.009))
for source,name,height in ASSETS:
    mesh=trimesh.load(SOURCE/source,force='mesh')
    mesh.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2,[1,0,0]))
    mesh.apply_scale(height/mesh.extents[2])
    bounds=mesh.bounds
    mesh.apply_translation([-bounds[:,0].mean(),-bounds[:,1].mean(),-bounds[0,2]])
    mesh.export(HERE/name)
# A small agglomerate, generated once and scattered deterministically in scene.
rng=np.random.default_rng(2711)
grain=trimesh.creation.icosphere(subdivisions=1,radius=.003)
grain.vertices *= rng.uniform(.78,1.20,(len(grain.vertices),1))
grain.vertices[:,2]*=.65
grain.export(HERE/'agcl_grain.glb')
