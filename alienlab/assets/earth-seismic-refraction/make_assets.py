"""CL original seismic apparatus, CC0-1.0; metre units, z up."""
from pathlib import Path
import math
import numpy as np
import trimesh

HERE = Path(__file__).parent
body = trimesh.creation.cylinder(radius=.012, height=.025, sections=48)
body.apply_translation((0,0,.0125))
cap = trimesh.creation.cylinder(radius=.014, height=.004, sections=48)
cap.apply_translation((0,0,.025))
trimesh.util.concatenate([body,cap]).export(HERE/'geophone.glb')
core = trimesh.creation.cylinder(radius=.025, height=.22, sections=80)
core.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2,(0,1,0)))
core.apply_translation((0,0,.025))
rng = np.random.default_rng(84)
colors = np.tile([150,142,124,255],(len(core.faces),1))
colors[:,:3] += rng.integers(-22,23,(len(core.faces),1))
core.visual.face_colors = colors.astype(np.uint8)
core.export(HERE/'saturated_core.glb')
