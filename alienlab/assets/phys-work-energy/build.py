"""Original CL dynamics-cart geometry, metres and z-up; CC0-1.0."""
from pathlib import Path

import numpy as np
import trimesh


def build():
    scene = trimesh.Scene()

    def box(name, center, extents, color):
        mesh = trimesh.creation.box(extents=extents)
        mesh.apply_translation(center)
        mesh.visual.vertex_colors = color
        scene.add_geometry(mesh, node_name=name)

    def wheel(name, x, y, radius, length, color):
        mesh = trimesh.creation.cylinder(radius=radius, height=length, sections=48)
        mesh.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, (1, 0, 0)))
        mesh.apply_translation((x, y, .022))
        mesh.visual.vertex_colors = color
        scene.add_geometry(mesh, node_name=name)

    box('aluminium_chassis', (-.090, 0, .050), (.168, .106, .029), (150, 161, 157, 255))
    box('load_tray', (-.090, 0, .071), (.124, .084, .012), (103, 112, 103, 255))
    box('front_buffer', (-.006, 0, .047), (.012, .055, .035), (32, 37, 31, 255))
    for x in (-.143, -.038):
        for y in (-.061, .061):
            wheel(f'wheel_{x}_{y}', x, y, .022, .014, (25, 28, 25, 255))
            wheel(f'hub_{x}_{y}', x, y + np.sign(y)*.008, .009, .002, (187, 193, 187, 255))
    for y in (-.045, .045):
        box(f'tray_edge_{y}', (-.090, y, .082), (.127, .004, .020), (103, 112, 103, 255))
    scene.export(Path(__file__).with_name('dynamics_cart.glb'))


if __name__ == '__main__':
    build()
