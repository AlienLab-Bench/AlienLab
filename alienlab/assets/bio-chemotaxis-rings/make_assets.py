"""Original CC0 colony mesh, metres, base on z=0. No external data."""
from pathlib import Path
import numpy as np
import trimesh

root = Path(__file__).parent
mesh = trimesh.creation.uv_sphere(radius=1., count=[12,20])
mesh.vertices *= [.00105,.0009,.00032]
mesh.vertices[:,2] = np.maximum(0,mesh.vertices[:,2])
mesh.vertices[:,:2] *= (1+.045*np.sin(np.arange(len(mesh.vertices))*2.1))[:,None]
mesh.export(root/'colony.glb')
