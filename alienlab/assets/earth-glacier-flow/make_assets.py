"""Original CC0 glacier-rig jack handwheel, in metres, z up, bottom at zero."""
from pathlib import Path
import numpy as np
import trimesh

parts=[trimesh.creation.annulus(r_min=.020,r_max=.028,height=.010,sections=48),
       trimesh.creation.cylinder(radius=.009,height=.016,sections=32)]
parts[0].apply_translation((0,0,.008))
parts[1].apply_translation((0,0,.008))
for angle in (0,np.pi/2):
    spoke=trimesh.creation.box(extents=(.047,.005,.005))
    spoke.apply_transform(trimesh.transformations.rotation_matrix(angle,(0,0,1)))
    spoke.apply_translation((0,0,.008))
    parts.append(spoke)
trimesh.util.concatenate(parts).export(Path(__file__).with_name('jack_handwheel.glb'))
