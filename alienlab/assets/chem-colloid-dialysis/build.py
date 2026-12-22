"""Original metre-scale geometry for the colloid laboratory; CL project, CC0-1.0."""
from pathlib import Path
import numpy as np
import trimesh
from alienlab.kit import vessel_mesh, lathe_mesh

HERE=Path(__file__).resolve().parent

def cylinder(radius,height):
    mesh=trimesh.creation.cylinder(radius=radius,height=height,sections=64)
    mesh.vertices[:,2]+=height/2
    sides=np.abs(mesh.face_normals[:,2])<.5
    return trimesh.util.concatenate([mesh.submesh([np.flatnonzero(sides)],append=True),
                                    mesh.submesh([np.flatnonzero(~sides)],append=True)])

if __name__=='__main__':
    outer=[(.012*np.sin(a),.012*(1-np.cos(a))) for a in np.linspace(0,np.pi/2,20)]
    outer += [(.012,h) for h in np.linspace(.013,.16,30)]
    inner=[(max(0,r-.0008),max(.0008,h)) for r,h in reversed(outer)]
    lathe_mesh([(0,0),*outer,*inner,(0,.0008)],segments=96).export(HERE/'observation_tube.glb')
    cylinder(.0105,.05).export(HERE/'settled_bed.glb')
    mesh=trimesh.creation.icosphere(subdivisions=1,radius=.003)
    mesh.vertices*=np.array([1.4,.85,.40])
    mesh.export(HERE/'soap_crystal.glb')
