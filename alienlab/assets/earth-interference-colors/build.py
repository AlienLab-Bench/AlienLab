"""CL original microscope slide holder, metres and z-up; CC0-1.0."""
from pathlib import Path
import trimesh

root = Path(__file__).parent
parts = []
for centre, size in [((0,0,.003),(.11,.07,.006)),
                     ((-.047,0,.008),(.012,.07,.004)),
                     ((.047,0,.008),(.012,.07,.004)),
                     ((0,.029,.008),(.082,.012,.004))]:
    mesh = trimesh.creation.box(size)
    mesh.apply_translation(centre)
    parts.append(mesh)
trimesh.util.concatenate(parts).export(root/'slide_holder.glb')
