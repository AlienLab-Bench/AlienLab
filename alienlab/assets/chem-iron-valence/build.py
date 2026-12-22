"""CL original metre-scale observation-cell meshes; CC0-1.0."""
from pathlib import Path
import numpy as np
import trimesh
from alienlab.kit import lathe_mesh

DEST = Path(__file__).parent
profile = [(0, 0), (.009, 0)]
profile += [(.009, z) for z in np.linspace(.001, .150, 60)]
profile += [(.0082, .150)]
profile += [(.0082, z) for z in np.linspace(.149, .0012, 60)]
profile += [(0, .0012)]
lathe_mesh(profile).export(DEST / 'observation_cell.glb')


def cylinder(radius, height):
    mesh = trimesh.creation.cylinder(radius=radius, height=height, sections=96)
    mesh.vertices[:, 2] += height / 2
    side = np.abs(mesh.face_normals[:, 2]) < .5
    return trimesh.util.concatenate([
        mesh.submesh([np.flatnonzero(side)], append=True),
        mesh.submesh([np.flatnonzero(~side)], append=True)])


cylinder(.0080, .030).export(DEST / 'sediment_bed.glb')
cylinder(.0080, .080).export(DEST / 'liquid_column.glb')
