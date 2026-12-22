"""Rebuild original CC0 metre-scale microcrystals, syringe barrel and loop."""
from pathlib import Path
import numpy as np
import trimesh

HERE = Path(__file__).resolve().parent


def crystal():
    # Flat hexagonal plates with bevelled ends, 100 um reference long axis.
    outline = np.array([[-.5, -.30], [-.36, -.5], [.36, -.5], [.5, -.30],
                        [.5, .30], [.36, .5], [-.36, .5], [-.5, .30]])
    vertices = np.array([[x*1e-4, y*1e-4, z] for z in (0., 1e-5) for x,y in outline])
    faces=[]
    for i in range(1,7):
        faces.extend([(0, i+1, i), (8, 8+i, 8+i+1)])
    for i in range(8):
        j=(i+1)%8; faces.extend([(i,j,8+j),(i,8+j,8+i)])
    return trimesh.Trimesh(vertices,faces)


def build():
    crystal().export(HERE/'microcrystal.glb')
    # Custom Hamilton-like barrel (not a manufacturer's geometry).
    barrel=trimesh.creation.cylinder(radius=.006, height=.065, sections=48)
    barrel.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[0,1,0]))
    barrel.apply_translation([0,0,.006])
    barrel.export(HERE/'syringe_barrel.glb')


if __name__=='__main__':
    build()
