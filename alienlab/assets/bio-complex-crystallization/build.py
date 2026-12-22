"""Original metre-scale hexagonal protein-crystal prism. CL project, CC0-1.0."""
from pathlib import Path
import numpy as np
import trimesh


def crystal_mesh():
    # A one-micrometre long hexagonal prism; optical magnification is applied
    # by the microscope, while the same source mesh is used on the real plate.
    vertices=[]
    for x in (-.5e-6,.5e-6):
        for i in range(6):
            a=2*np.pi*i/6
            vertices.append((x,.16e-6*np.sin(a),.20e-6*np.cos(a)))
    faces=[]
    for i in range(6):
        j=(i+1)%6
        faces.extend(((i,j,j+6),(i,j+6,i+6)))
    for i in range(1,5):
        faces.extend(((0,i+1,i),(6,6+i,6+i+1)))
    return trimesh.Trimesh(vertices=np.asarray(vertices),faces=np.asarray(faces),process=False)


if __name__=='__main__':
    crystal_mesh().export(Path(__file__).with_name('crystal.glb'))
