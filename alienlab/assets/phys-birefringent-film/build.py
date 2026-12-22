"""Build the original metre-scale optics ring (CC0-1.0). Run from any directory."""
from pathlib import Path
import numpy as np
import trimesh

ring = trimesh.creation.annulus(r_min=.027, r_max=.037, height=.012, sections=64)
ring.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2, [1, 0, 0]))
ring.apply_translation([0, 0, .037])
ring.export(Path(__file__).with_name('optics_ring.glb'))
