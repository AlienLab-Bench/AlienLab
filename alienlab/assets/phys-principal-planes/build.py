"""CL original, CC0-1.0: metre-scale lens elements and threaded mounting cells."""
from pathlib import Path
import numpy as np
import trimesh

folder = Path(__file__).resolve().parent
radius = .032
profile = [(0., -.006), *[(r, -.0015-.0045*(1-(r/radius)**2))
            for r in np.linspace(.001, radius, 40)],
           *[(r, .0015+.0045*(1-(r/radius)**2)) for r in np.linspace(radius, 0, 40)]]
ring = [(.032, -.008), (.039, -.008), (.040, -.006), (.040, .006),
        (.039, .008), (.032, .008), (.032, -.008)]
for name, outline in (('element', profile), ('cell', ring)):
    mesh = trimesh.creation.revolve(outline, sections=80)
    mesh.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2, (0, 1, 0)))
    mesh.export(folder / (name+'.glb'))
