"""Original CL optical meshes, CC0-1.0. Run from the repository root.

Dimensions are metres; lenses are centred on their optical axes, along +x.
The dynamic source masks, projection surfaces and supports live in scene.py.
"""
from pathlib import Path
import numpy as np
import trimesh

folder = Path(__file__).resolve().parent
radius = .041
profile = [(0, -.0055), *[(r, -.0015-.004*(1-(r/radius)**2))
           for r in np.linspace(.001, radius, 48)],
           *[(r, .0015+.004*(1-(r/radius)**2)) for r in np.linspace(radius, 0, 48)]]
for name, outline in [('lens',profile),('ring',[(.041,-.007),(.046,-.007),(.046,.007),(.041,.007),(.041,-.007)])]:
    mesh = trimesh.creation.revolve(outline, sections=96)
    mesh.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,(0,1,0)))
    mesh.export(folder / f'{name}.glb')
