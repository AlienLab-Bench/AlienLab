"""Generate the original metre-scale capsule shell used by the optical relay."""
from pathlib import Path
import trimesh

directory = Path(__file__).resolve().parent
capsule = trimesh.creation.icosphere(subdivisions=3, radius=25e-9)
capsule.export(directory / 'capsule_shell.glb')

