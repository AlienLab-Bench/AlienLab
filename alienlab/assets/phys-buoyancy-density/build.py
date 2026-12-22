"""Original meter spring half-turn and wood-grain geometry, metres/z-up; CC0-1.0."""
from pathlib import Path
import numpy as np
import trimesh

HERE = Path(__file__).parent


def wire(points, radius):
    return trimesh.util.concatenate([
        trimesh.creation.cylinder(radius=radius, sections=8, segment=[a, b])
        for a, b in zip(points[:-1], points[1:])
    ])


if __name__ == '__main__':
    t = np.linspace(0, np.pi, 25)
    spring = wire(np.column_stack((.012*np.cos(t), .012*np.sin(t), np.zeros_like(t))), .0008)
    spring.export(HERE / 'meter_spring.glb')
    lines = []
    for i, x in enumerate(np.linspace(-.020, .020, 9)):
        extent = np.sqrt(.025**2-x*x)*.97
        z = np.linspace(-extent, extent, 25)
        y = -np.sqrt(np.maximum(0, .02515**2-x*x-z*z))
        points = np.column_stack((np.full(len(z), x), y, z))
        lines.append(wire(points, .00016 if i % 3 else .00028))
    trimesh.util.concatenate(lines).export(HERE / 'wood_grain.glb')
