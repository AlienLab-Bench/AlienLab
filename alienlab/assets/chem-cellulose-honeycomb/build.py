"""Original CL geometry, CC0-1.0; all coordinates in metres, z up."""
from pathlib import Path
import trimesh

root=Path(__file__).parent
# Unit-radius domain surface, instanced at calibrated optical magnification.
trimesh.creation.icosphere(subdivisions=1,radius=1.).export(root/'ti_domain.glb')
# An actual-size microhoneycomb tube blank for reproducible external inspection.
trimesh.creation.cylinder(radius=.0065,height=.07,sections=48,
                         transform=trimesh.transformations.translation_matrix((0,0,.035))).export(root/'monolith_blank.glb')
