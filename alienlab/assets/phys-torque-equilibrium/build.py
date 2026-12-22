"""Original CL torque-apparatus meshes, CC0-1.0. Dimensions in metres, z up."""
from pathlib import Path
import math
import numpy as np
import trimesh

HERE = Path(__file__).resolve().parent


def spring():
    # Ten helical turns, 40 mm unloaded length, 7 mm coil diameter, 0.7 mm wire.
    t = np.linspace(0, 20 * math.pi, 641)
    centres = np.column_stack((.0035 * np.cos(t), .0035 * np.sin(t), .04 * t / t[-1]))
    tangent = np.gradient(centres, axis=0)
    tangent /= np.linalg.norm(tangent, axis=1)[:, None]
    radial = np.column_stack((np.cos(t), np.sin(t), np.zeros_like(t)))
    cross = np.cross(tangent, radial)
    phi = np.arange(8) * 2 * math.pi / 8
    vertices = (centres[:, None] + .00035 * (radial[:, None] * np.cos(phi)[None, :, None]
                + cross[:, None] * np.sin(phi)[None, :, None])).reshape((-1, 3))
    faces = []
    for i in range(len(t) - 1):
        for j in range(8):
            a, b = i * 8 + j, i * 8 + (j + 1) % 8
            faces.extend(((a, b, b + 8), (a, b + 8, a + 8)))
    return trimesh.Trimesh(vertices=vertices, faces=np.asarray(faces), process=False)


def wheel():
    # A smooth, shallow V groove and raised side flanges. Axis is +y.
    p = [(0, -.007), (.019, -.007), (.022, -.006), (.022, -.004), (.018, 0),
         (.022, .004), (.022, .006), (.019, .007), (0, .007)]
    m = trimesh.creation.revolve(np.asarray(p), sections=64)
    m.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, (1, 0, 0)))
    return m


def weight():
    return trimesh.creation.revolve(np.asarray([(0, 0), (.018, 0), (.019, .002),
           (.019, .020), (.016, .023), (.006, .023), (.006, .028), (0, .028)]), sections=64)


if __name__ == '__main__':
    for name, mesh in [('helical_spring', spring()), ('grooved_pulley', wheel()), ('slotted_weight', weight())]:
        mesh.export(HERE / (name + '.glb'))
