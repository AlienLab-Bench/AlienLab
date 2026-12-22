"""Reproduce the original CL prism; metres, z-up, underside z=0. CC0-1.0."""
from pathlib import Path
import importlib.util
import sys
import numpy as np
import trimesh
from PIL import Image

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parents[2]))
base = np.array([[-.045, -.030], [.045, -.030], [0., .044]])
vertices = np.array([[x, y, z] for z in (0., .070) for x, y in base])
prism = trimesh.convex.convex_hull(vertices)
prism.unmerge_vertices()  # Optical interfaces have flat, unaveraged normals.
prism.export(root/'prism.glb')

scene_file = root.parents[2]/'labs/physics/phys-prism-dispersion/scene.py'
spec = importlib.util.spec_from_file_location('prism_artwork', scene_file)
scene = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scene)
Image.fromarray(scene.angular_graticule()).save(root/'angular_graticule.png')
Image.fromarray(scene.table_graticule()).save(root/'table_graticule.png')
Image.fromarray(scene.inscription(['He  /  SPECTRAL LAMP'], 700, 90)).save(root/'lamp_label.png')
Image.fromarray(scene.inscription(['PRISM SPECTROMETER'], 900, 90)).save(root/'instrument_label.png')
