"""Original CC0 metre-scale torsion head; no downloaded geometry."""
from pathlib import Path
import trimesh
import numpy as np

folder = Path(__file__).parent
parts = []
for radius, height, bottom in ((.031,.008,0),(.018,.035,.008),(.025,.007,.043)):
    mesh = trimesh.creation.cylinder(radius=radius,height=height,sections=64)
    mesh.apply_translation((0,0,bottom+height/2))
    parts.append(mesh)
for angle in np.linspace(0,2*np.pi,4,endpoint=False):
    mesh=trimesh.creation.cylinder(radius=.003,height=.006,sections=6)
    mesh.apply_translation((.024*np.cos(angle),.024*np.sin(angle),.009))
    parts.append(mesh)
trimesh.util.concatenate(parts).export(folder/'torsion_head.glb')
