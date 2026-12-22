"""Original meter-scale, Z-up disk-diffusion bench props; CC0-1.0."""
from pathlib import Path
import numpy as np
import trimesh

ROOT = Path(__file__).resolve().parent


def rod(a, b, radius):
    return trimesh.creation.cylinder(radius, segment=np.array([a, b]), sections=20)


def save(name, parts):
    mesh = trimesh.util.concatenate(parts)
    mesh.apply_translation([0, 0, -mesh.bounds[0, 2]])
    mesh.export(ROOT / name)


if __name__ == "__main__":
    save("spreader.glb", [rod((-.05, 0, .002), (.035, 0, .002), .0015),
                         rod((.035, 0, .002), (.035, .025, .002), .0015)])
    save("forceps.glb", [rod((-.05, 0, .001), (.045, y, .001), .0012)
                         for y in (-.006, .006)] +
                        [rod((-.05, -.001, .001), (-.05, .001, .001), .0015)])
