"""CL original, CC0-1.0. Metre-scale oil-drop pressure chamber casing."""
from pathlib import Path
import trimesh
import numpy as np


def build():
    parts = []
    for radius, height, z in ((.105, .012, .006), (.098, .014, .105), (.075, .012, .120)):
        part = trimesh.creation.cylinder(radius=radius, height=height, sections=96)
        part.apply_translation((0, 0, z))
        parts.append(part)
    # Rear and side walls leave a wide front opening for the observation window.
    for angle in np.linspace(0, np.pi, 40):
        part = trimesh.creation.box((.011, .011, .086))
        part.apply_translation((.091*np.cos(angle), .091*np.sin(angle), .055))
        parts.append(part)
    mesh = trimesh.util.concatenate(parts)
    mesh.export(Path(__file__).with_name('chamber.glb'))


if __name__ == '__main__':
    build()
