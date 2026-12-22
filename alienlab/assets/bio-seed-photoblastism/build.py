"""CL original metre-scale seed models, CC0-1.0."""
from pathlib import Path
import numpy as np
import trimesh

HERE = Path(__file__).resolve().parent

def seed_mesh():
    m=trimesh.creation.icosphere(subdivisions=3)
    x,y,z=m.vertices.T
    # Lettuce achene: narrow ellipsoid, with shallow longitudinal ridges.
    a=np.arctan2(z,y)
    f=1+.055*np.cos(7*a)*(1-x*x)
    m.vertices=np.column_stack((x*.0028,y*.0011*f,z*.00085*f+.00085))
    return m

if __name__=='__main__':
    seed_mesh().export(HERE/'lettuce_seed.glb')
