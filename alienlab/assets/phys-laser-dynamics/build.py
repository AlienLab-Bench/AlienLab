"""Original metre-scale optical hardware, generated with trimesh (MIT dependency)."""
from pathlib import Path
import math
import trimesh

ROOT=Path(__file__).resolve().parent

def save(name, meshes):
    trimesh.util.concatenate(meshes).export(ROOT/name)

# Optical mount: 62-mm circular frame, clear 34-mm opening, axis along +x.
# The 36-mm optics overlap the frame by 1 mm at the rim and are retained.
ring=trimesh.creation.annulus(r_min=.017,r_max=.031,height=.012,sections=64)
ring.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2,[0,1,0]))
save('optic_mount.glb',[ring])
# Brass crystal insert: 7-mm bore, 38-mm outside diameter, 8-mm length.
# The sleeve grips the 7-mm YAG rod and seats into the larger optical mount.
sleeve=trimesh.creation.annulus(r_min=.0035,r_max=.019,height=.008,sections=64)
sleeve.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2,[0,1,0]))
save('crystal_sleeve.glb',[sleeve])
# Sliding carriage for a 40-mm rail, with four visible fastening recesses.
base=trimesh.creation.box(extents=(.072,.08,.018));base.apply_translation((0,0,.009))
blocks=[base]
for y in (-.032,.032):
    lip=trimesh.creation.box(extents=(.072,.009,.012));lip.apply_translation((0,y,.024));blocks.append(lip)
save('rail_carriage.glb',blocks)
# Nd:YAG rod axis +x, 7-mm diameter and 10-mm optical length.
crystal=trimesh.creation.cylinder(radius=.0035,height=.010,sections=64)
crystal.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2,[0,1,0]))
save('yag_rod.glb',[crystal])
