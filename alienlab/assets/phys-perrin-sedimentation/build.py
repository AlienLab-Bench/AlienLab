"""Original CC0-1.0, metre-scale z-up aluminium microscope stage."""
from pathlib import Path
import trimesh

parts = []
# A central optical aperture with four solid supporting rails.
for extents, position in [((.16,.025,.012),(0,-.0675,.006)),
                           ((.16,.025,.012),(0,.0675,.006)),
                           ((.025,.11,.012),(-.0675,0,.006)),
                           ((.025,.11,.012),(.0675,0,.006))]:
    mesh = trimesh.creation.box(extents=extents)
    mesh.apply_translation(position)
    parts.append(mesh)
trimesh.util.concatenate(parts).export(Path(__file__).with_name('microscope_stage.glb'))
