"""Small graduated tube, gas syringe and faceted sugar grain in SI units."""
from pathlib import Path
import numpy as np
import trimesh
from alienlab.kit import lathe_mesh, vessel_mesh

root = Path(__file__).parent
tube = vessel_mesh('cylinder', radius=.0145, height=.145, wall=.001)
# Separate the normals at the sharp rim/side profile corners.
tube.unmerge_vertices()
tube.export(root / 'settling_tube.glb')
barrel = lathe_mesh([(0,0),(.01885,0),(.01885,.255),(.01785,.255),(.01785,.002),(0,.002)])
barrel.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2, (0,1,0)))
barrel.unmerge_vertices()
barrel.export(root / 'gas_barrel.glb')
grain = trimesh.creation.icosphere(subdivisions=0, radius=.001)
grain.apply_scale((1.35,.8,1.0))
grain.export(root / 'sugar_crystal.glb')
