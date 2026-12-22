"""Rebuild the original metre-scale optical holder assets (CC0-1.0)."""
from pathlib import Path
import math
import trimesh


def build():
    folder = Path(__file__).resolve().parent
    # An annular machined mount, with its optical axis along +x.
    ring = trimesh.creation.revolve([[.046,-.006],[.055,-.006],[.055,.006],
                                    [.046,.006],[.046,-.006]], sections=96)
    ring.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2, [0,1,0]))
    ring.export(folder/'polarizer_ring.glb')
    # Sheet material stays separate so the environment can assign optical glass.
    disk = trimesh.creation.cylinder(radius=.0455, height=.0015, sections=96)
    disk.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2, [0,1,0]))
    disk.export(folder/'polarizer_sheet.glb')


if __name__ == '__main__':
    build()
