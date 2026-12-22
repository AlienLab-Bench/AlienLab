"""Original CL spring turn, metre units, CC0-1.0."""
from pathlib import Path
import numpy as np
import trimesh


def coil_mesh():
    angles=np.linspace(-np.pi/2,3*np.pi/2,65)
    pitch, radius, wire=.02,.025,.0012
    center=np.column_stack((pitch*(angles+np.pi/2)/(2*np.pi)-pitch/2,
                            radius*np.cos(angles),radius*np.sin(angles)))
    tangent=np.column_stack((np.full(len(angles),pitch/(2*np.pi)),
                             -radius*np.sin(angles),radius*np.cos(angles)))
    tangent/=np.linalg.norm(tangent,axis=1)[:,None]
    outward=np.column_stack((np.zeros(len(angles)),np.cos(angles),np.sin(angles)))
    normal=np.cross(tangent,outward)
    section=np.arange(8)*2*np.pi/8
    vertices=(center[:,None,:]+wire*(np.cos(section)[None,:,None]*outward[:,None,:]+
                                    np.sin(section)[None,:,None]*normal[:,None,:])).reshape(-1,3)
    faces=[]
    for i in range(len(angles)-1):
        for j in range(8):
            a=i*8+j;b=i*8+(j+1)%8;c=(i+1)*8+j;d=(i+1)*8+(j+1)%8
            faces.extend(((a,b,d),(a,d,c)))
    return trimesh.Trimesh(vertices=vertices,faces=faces,process=False)


if __name__=='__main__':
    coil_mesh().export(Path(__file__).with_name('coil_turn.glb'))
