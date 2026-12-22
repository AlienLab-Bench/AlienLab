"""CL original respiration apparatus meshes, CC0-1.0; metres, z up."""
from pathlib import Path
import numpy as np
import trimesh
from alienlab.kit import vessel_mesh

folder = Path(__file__).parent
if __name__ == '__main__':
    vessel_mesh('cylinder', radius=.007, height=.052, wall=.00065).export(folder / 'respiration_chamber.glb')
    seed = trimesh.creation.icosphere(subdivisions=3, radius=1)
    v = seed.vertices
    perturb = 1 + .035 * np.sin(v[:, 0] * 11) * np.cos(v[:, 2] * 8)
    seed.vertices = v * perturb[:, None] * [.0031, .0023, .0025]
    seed.export(folder / 'pea_seed.glb')
