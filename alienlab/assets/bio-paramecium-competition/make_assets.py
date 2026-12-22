"""Original metre-scale ciliate meshes. CL project, CC0-1.0."""
from pathlib import Path
import numpy as np
import trimesh

folder = Path(__file__).parent
for name, length, width, color in [('aurelia', .00019, .000065, [45, 111, 192, 255]),
                                    ('caudatum', .00028, .00010, [186, 69, 85, 255])]:
    body = trimesh.creation.icosphere(subdivisions=2)
    body.vertices *= [length/2, width/2, width*.22]
    body.vertices[:, 1] += width*.11*np.sin(body.vertices[:, 0]/length*5)
    body.visual = trimesh.visual.ColorVisuals(body, face_colors=color)
    nucleus = trimesh.creation.icosphere(subdivisions=1)
    nucleus.vertices *= [length*.13, width*.20, width*.10]
    nucleus.vertices += [-length*.08, 0, width*.20]
    nucleus.visual = trimesh.visual.ColorVisuals(nucleus, face_colors=[28, 44, 65, 255])
    parts = [body, nucleus]
    for i, t in enumerate(np.linspace(0, 2*np.pi, 18, endpoint=False)):
        p = np.array([length*.46*np.cos(t), width*.46*np.sin(t), 0.])
        q = p + np.array([np.cos(t), np.sin(t), .15])*width*.17
        cil = trimesh.creation.cylinder(radius=width*.012, segment=np.array([p, q]), sections=5)
        cil.visual = trimesh.visual.ColorVisuals(cil, face_colors=color)
        parts.append(cil)
    mesh = trimesh.util.concatenate(parts)
    mesh.export(folder / (name+'.glb'))
