"""CL original iron–EDTA dry-crystal grain, metres and z-up; CC0-1.0."""
from pathlib import Path
import numpy as np
import trimesh

mesh=trimesh.creation.icosphere(subdivisions=0,radius=1)
rng=np.random.default_rng(12)
mesh.vertices*=rng.uniform(.8,1.2,(len(mesh.vertices),1))
mesh.vertices*=np.array([.0048,.0031,.0026])
mesh.vertices[:,2]-=mesh.vertices[:,2].min()
mesh.export(Path(__file__).with_name('crystal_grain.glb'))
