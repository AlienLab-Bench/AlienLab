"""CL original optical mounts, SI metres, z-up, CC0-1.0."""
from pathlib import Path
import numpy as np
import trimesh

ROOT=Path(__file__).resolve().parent


def box(extents,position):
    part=trimesh.creation.box(extents)
    part.apply_translation(position)
    return part


def build():
    # Annular 90 mm rotation mount; its bore is along the optical x direction.
    ring=trimesh.creation.annulus(r_min=.028,r_max=.045,height=.014,sections=96)
    ring.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[0,1,0]))
    ring.export(ROOT/'rotation_mount.glb')
    rail=[box([1.18,.080,.012],[0,0,.006])]
    for y in (-.030,.030):rail.append(box([1.18,.008,.010],[0,y,.017]))
    trimesh.util.concatenate(rail).export(ROOT/'optical_rail.glb')
    # An 80 mm rectangular cell with an open optical tunnel and insulated electrodes.
    cell=[]
    for y in (-.018,.018):cell.append(box([.080,.012,.044],[0,y,0]))
    for z in (-.020,.020):cell.append(box([.080,.048,.006],[0,0,z]))
    trimesh.util.concatenate(cell).export(ROOT/'pockels_housing.glb')


if __name__=='__main__':build()
