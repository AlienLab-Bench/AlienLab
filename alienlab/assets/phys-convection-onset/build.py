"""Original metre-scale heated-cell chassis, CL project, CC0-1.0."""
from pathlib import Path
import trimesh

parts = []
for center, size in [((0, 0, .012), (.22, .18, .024)),
                     ((-.104, 0, .040), (.012, .18, .032)),
                     ((.104, 0, .040), (.012, .18, .032)),
                     ((0, -.084, .040), (.196, .012, .032)),
                     ((0, .084, .040), (.196, .012, .032))]:
    part = trimesh.creation.box(size)
    part.apply_translation(center)
    parts.append(part)
trimesh.util.concatenate(parts).export(Path(__file__).with_name('heated_cell.glb'))
