"""Rebuild original metre-scale polarimeter geometry (CL project, CC0-1.0)."""
from pathlib import Path
import math
import trimesh


def build():
    root = Path(__file__).resolve().parent
    # Asset centres coincide with the optical axis, not with the table surface.
    for name, inner, outer, length in (
        ('analyzer_ring', .037, .049, .018),
        ('cell_jacket', .014, .0155, .25),
        ('cell_collar', .0155, .024, .012),
    ):
        mesh = trimesh.creation.annulus(r_min=inner, r_max=outer, height=length, sections=96)
        mesh.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2, (0, 1, 0)))
        mesh.export(root / (name+'.glb'))


if __name__ == '__main__':
    build()
