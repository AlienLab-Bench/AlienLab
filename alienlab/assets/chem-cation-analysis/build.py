"""Original metre-scale filter crucible and irregular precipitate grain; CC0."""
from pathlib import Path
import numpy as np
import trimesh

folder = Path(__file__).parent
profile = np.array([(0, 0), (.018, 0), (.019, .004), (.022, .025),
                    (.0205, .025), (.017, .003), (0, .003)])
trimesh.creation.revolve(profile, sections=64).export(folder/'filter_crucible.glb')
grain = trimesh.creation.icosphere(subdivisions=1, radius=.0012)
rng = np.random.default_rng(86)
grain.vertices *= rng.uniform(.70, 1.3, (len(grain.vertices), 1))
grain.vertices[:, 2] *= .55
grain.vertices[:, 2] -= grain.vertices[:, 2].min()
grain.export(folder/'precipitate_grain.glb')
