"""CL original faceted thermochromic crystal, metre units; CC0-1.0."""
from pathlib import Path
import numpy as np
import trimesh

out = Path(__file__).parent
angles = np.linspace(0, 2*np.pi, 6, endpoint=False)
vertices = []
for z, radius in ((0, .0015), (.0016, .0023), (.0037, .0013)):
    for i, a in enumerate(angles):
        vertices.append([radius*np.cos(a)*(1+.10*np.sin(i)), radius*np.sin(a)*.75, z])
vertices.extend([[.00025, .00015, .0048], [0, 0, -.0003]])
crystal = trimesh.convex.convex_hull(vertices)
crystal.export(out / 'copper_crystal.glb')
