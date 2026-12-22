"""Original CL specimen mesh; CC0-1.0."""
from pathlib import Path
import trimesh
trimesh.creation.icosphere(subdivisions=2,radius=1.).export(Path(__file__).with_name('ps_sphere.glb'))
