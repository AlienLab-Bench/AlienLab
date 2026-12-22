"""Build the original metre-scale optical mount (CC0-1.0)."""
from pathlib import Path
import numpy as np
import trimesh

base = trimesh.creation.box((.09, .13, .025))
base.apply_translation((0, 0, .0125))
post = trimesh.creation.cylinder(radius=.012, height=.17, sections=40)
post.apply_translation((0, 0, .11))
ring = trimesh.creation.annulus(r_min=.043, r_max=.057, height=.06, sections=80)
ring.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2, (0, 1, 0)))
ring.apply_translation((0, 0, .245))
mesh = trimesh.util.concatenate((base, post, ring))
mesh.export(Path(__file__).with_name('optical_mount.glb'))
