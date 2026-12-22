"""CL-authored metre-scale cabochon; no external mesh input."""
from pathlib import Path
import trimesh
root=Path(__file__).parent
mesh=trimesh.creation.icosphere(subdivisions=3,radius=1)
radius=(1e-6/(mesh.volume*.6))**(1/3)
mesh.vertices *= [radius,radius,radius*.6]
mesh.vertices[:,2] += radius*.6
mesh.export(root/'cabochon.glb')
