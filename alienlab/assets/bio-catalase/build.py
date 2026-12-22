"""CL original, CC0-1.0: metre-scale disk, reaction cylinder and syringe barrel.
Run from repository root with PYTHONPATH=..
"""
from pathlib import Path
import numpy as np
import trimesh
from alienlab.kit import lathe_mesh
HERE=Path(__file__).parent

def subdivide(profile):
    points=[]
    for a,b in zip(profile,profile[1:]):
        for t in np.linspace(0,1,max(2,int(np.linalg.norm(np.array(b)-a)/.003)+1),endpoint=False):
            points.append(np.array(a)*(1-t)+np.array(b)*t)
    points.append(profile[-1])
    return lathe_mesh(points,96)

trimesh.creation.cylinder(radius=.0068,height=.002,sections=64).export(HERE/'filter_disk.glb')
subdivide([(.019,0),(.019,.27),(.0178,.27),(.0178,.0015),(.0015,.0015),(.0015,0),(.019,0)]).export(HERE/'syringe_barrel.glb')
subdivide([(0,0),(.009,0),(.009,.17),(.0085,.17),(.0085,.001),(0,.001),(0,0)]).export(HERE/'reaction_cylinder.glb')
