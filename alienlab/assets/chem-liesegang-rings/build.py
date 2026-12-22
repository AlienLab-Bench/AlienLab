"""CL original, CC0-1.0. Metre-scale horizontal 80 mm gel observation tube."""
from pathlib import Path
import math
import numpy as np
import trimesh
from alienlab.kit import lathe_mesh

folder = Path(__file__).parent
# Subdivided straight walls keep rim normals local to the rim, avoiding a false
# longitudinal lens over the whole tube when the mesh normals are smoothed.
profile = [(.0046,float(z)) for z in np.linspace(-.042,.042,85)]
profile += [(.00425,float(z)) for z in np.linspace(.042,-.042,85)]
tube = lathe_mesh(profile, segments=96)
tube.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2, [0, 1, 0]))
# A split observation tube exposes the set gel to the macro camera while the
# lower glass half supports it. This is a physical opening, not transparent ink.
tube.update_faces((tube.triangles[:,:,2] <= 1e-10).all(axis=1))
tube.remove_unreferenced_vertices()
tube.export(folder / 'observation_tube.glb')
