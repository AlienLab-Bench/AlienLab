"""Original CC0-1.0 metre-scale geometry for PEG/gold microscopy and vials."""
from pathlib import Path
import trimesh
import numpy as np

ROOT = Path(__file__).resolve().parent

def build():
    # A unit-radius sphere is scaled only inside the microscope's optical image.
    trimesh.creation.icosphere(subdivisions=2, radius=1).export(ROOT / 'gold_core.glb')
    profile = [(0,0),(.016,0),(.017,.003),(.017,.044),(.012,.052),(.012,.067),
               (.0105,.067),(.0105,.052),(.0155,.044),(.0155,.002),(0,.002)]
    trimesh.creation.revolve(np.array(profile), sections=80).export(ROOT / 'product_vial.glb')

if __name__ == '__main__':
    build()
