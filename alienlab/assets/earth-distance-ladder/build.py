"""CL original teaching telescope, metres/z-up; CC0-1.0."""
from pathlib import Path
import numpy as np
import trimesh


def cylinder(a, b, radius, color):
    a, b = np.array(a), np.array(b)
    mesh = trimesh.creation.cylinder(radius=radius, segment=np.array([a, b]), sections=64)
    mesh.visual.vertex_colors = color
    return mesh


def box(center, size, color):
    mesh = trimesh.creation.box(size)
    mesh.apply_translation(center)
    mesh.visual.vertex_colors = color
    return mesh


parts = [box((0, 0, .018), (.35, .38, .036), (36, 42, 46, 255)),
         cylinder((0, 0, .036), (0, 0, .22), .035, (105, 110, 114, 255))]
for x in (-.10, .10):
    parts += [box((x, 0, .25), (.025, .11, .18), (44, 48, 52, 255)),
              cylinder((x, 0, .31), (0, 0, .31), .018, (110, 115, 120, 255))]
parts += [cylinder((0, -.19, .255), (0, .23, .375), .082, (204, 207, 193, 255)),
          cylinder((0, .21, .369), (0, .25, .381), .087, (24, 28, 33, 255)),
          cylinder((0, .251, .3813), (0, .253, .3819), .073, (24, 44, 58, 255)),
          cylinder((0, -.225, .245), (0, -.19, .255), .085, (28, 33, 39, 255)),
          cylinder((0, -.28, .229), (0, -.225, .245), .022, (68, 72, 76, 255))]
trimesh.Scene(parts).export(Path(__file__).with_name('telescope.glb'))
