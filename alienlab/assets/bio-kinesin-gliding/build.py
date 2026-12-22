"""Reproduce original metre-scale, z-up gliding apparatus assets (CC0-1.0)."""
from pathlib import Path
import numpy as np
import trimesh


def build():
    folder = Path(__file__).resolve().parent
    # Low-profile 100 x 80 mm heated stage, with a recessed slide seat.
    blocks = []
    for size, location in [((.10, .08, .026), (0, 0, .013)),
                           ((.09, .013, .005), (0, -.033, .0285)),
                           ((.09, .013, .005), (0, .033, .0285))]:
        mesh = trimesh.creation.box(size)
        mesh.apply_translation(location)
        blocks.append(mesh)
    trimesh.util.concatenate(blocks).export(folder / 'heated_stage.glb')
    slide = trimesh.creation.box((.076, .026, .001))
    slide.apply_translation((0, 0, .0005))
    slide.export(folder / 'slide.glb')
    # Local x is the segment axis; render-time scale gives physical optical length.
    segment = trimesh.creation.cylinder(radius=1, height=1, sections=12)
    segment.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, (0, 1, 0)))
    segment.export(folder / 'unit_segment.glb')


if __name__ == '__main__':
    build()
