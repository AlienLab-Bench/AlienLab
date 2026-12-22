"""CL original metre-scale biological display meshes; CC0-1.0."""
from pathlib import Path
import numpy as np
import trimesh

OUT = Path(__file__).parent

def leaf():
    vertices = [(0., 0., 0.)]
    n = 32
    for i in range(n):
        t = 2*np.pi*i/n
        vertices.append((.026*(1+np.cos(t)), .016*np.sin(t), .003*np.sin(t)**2))
    faces = [(0, 1+i, 1+(i+1)%n) for i in range(n)]
    m = trimesh.Trimesh(vertices, faces, process=False)
    return trimesh.util.concatenate([m, trimesh.Trimesh(vertices, np.array(faces)[:,::-1], process=False)])

leaf().export(OUT/'leaf.glb')
parts = []
for i in range(11):
    m = trimesh.creation.icosphere(subdivisions=2, radius=.0029)
    m.apply_scale((1.1, .84, .83))
    m.apply_translation((i*.0034, .0012*np.sin(i*.65), .0024))
    parts.append(m)
trimesh.util.concatenate(parts).export(OUT/'larva.glb')
m = trimesh.creation.icosphere(subdivisions=2, radius=.0015)
m.apply_scale((1.1,.8,.8)); m.apply_translation((0,0,.0012))
m.export(OUT/'frass.glb')
