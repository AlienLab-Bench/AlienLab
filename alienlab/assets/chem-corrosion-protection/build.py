"""Original CL corrosion apparatus geometry; CC0-1.0, metres and z-up."""
from pathlib import Path
import numpy as np
import trimesh

HERE = Path(__file__).parent


def tube(name, radius, height, wall, depth_radius=None):
    # Optical observation cells have flat front/back windows. They retain
    # real wall thickness and an open top without cylindrical lens distortion.
    depth = radius if depth_radius is None else depth_radius
    panels = []
    for center, size in [
        ((0, 0, wall/2), (2*radius, 2*depth, wall)),
        ((-radius+wall/2, 0, height/2), (wall, 2*depth, height)),
        ((radius-wall/2, 0, height/2), (wall, 2*depth, height)),
        ((0, -depth+wall/2, height/2), (2*(radius-wall), wall, height)),
        ((0, depth-wall/2, height/2), (2*(radius-wall), wall, height)),
    ]:
        panel = trimesh.creation.box(extents=size)
        panel.unmerge_vertices()
        panel.apply_translation(center)
        panels.append(panel)
    mesh = trimesh.util.concatenate(panels)
    mesh.export(HERE / f"{name}.glb")


tube("corrosion_tube", .015, .119, .00065)
# SAPIEN's default secondary-ray tMin is 1 mm: leave >1 mm clearance
# between the inner front window and the sediment instead of skipping its face.
tube("settling_tube", .0064, .216, .00055, depth_radius=.008)
rng = np.random.default_rng(213)
grain = trimesh.creation.icosphere(subdivisions=1, radius=1)
grain.vertices *= rng.uniform(.65, 1.2, (len(grain.vertices), 1))
grain.vertices *= (.0008, .00045, .0006)
grain.export(HERE / "corrosion_grain.glb")
crystal = trimesh.creation.icosphere(subdivisions=0, radius=1)
crystal.vertices *= (.0018, .0014, .0027)
crystal.export(HERE / "magnesium_crystal.glb")
