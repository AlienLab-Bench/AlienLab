"""CL original shallow assay-spot mesh, metres and z-up, CC0-1.0."""
from pathlib import Path
import math
import numpy as np
import trimesh


def build():
    vertices = [[0,0,.00015]]
    segments = 64
    for radius, height in ((.00080,.00010),(.00112,0.)):
        for j in range(segments):
            angle = j*2*math.pi/segments
            r = radius*(1+.025*math.sin(5*angle)+.015*math.cos(3*angle))
            vertices.append([r*math.cos(angle),r*math.sin(angle),height])
    faces = []
    for j in range(segments):
        a,b = 1+j,1+(j+1)%segments
        faces += [[0,a,b],[a,a+segments,b+segments],[a,b+segments,b]]
    mesh = trimesh.Trimesh(vertices=np.array(vertices),faces=np.array(faces),process=False)
    mesh.export(Path(__file__).with_name('assay_spot.glb'))


if __name__ == '__main__':
    build()
