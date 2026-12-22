"""Original millimetre-scale fly vouchers; CC0-1.0."""
from pathlib import Path
import numpy as np
import trimesh

DEST = Path(__file__).parent


def fly(eye, body, wing):
    model = trimesh.Scene()
    gold = (145, 88, 28, 255) if not body else (24, 25, 27, 255)
    dark = (36, 29, 22, 255)
    red = (190, 12, 8, 255) if not eye else (238, 230, 192, 255)
    membrane = (125, 142, 151, 255)

    def add(mesh, color):
        mesh.visual = trimesh.visual.TextureVisuals(material=trimesh.visual.material.PBRMaterial(
            baseColorFactor=color, metallicFactor=0., roughnessFactor=.65))
        model.add_geometry(mesh)

    def ellipsoid(center, radii, color):
        mesh = trimesh.creation.icosphere(subdivisions=2)
        mesh.vertices *= np.array(radii)
        mesh.apply_translation(center)
        add(mesh, color)

    def wire(a, b, radius, color):
        add(trimesh.creation.cylinder(radius, segment=np.array([a, b]), sections=7), color)

    ellipsoid((0, -.00055, .00038), (.00040, .00082, .00034), gold)
    ellipsoid((0, .00038, .00043), (.00043, .00050, .00037), gold)
    ellipsoid((0, .00103, .00040), (.00037, .00032, .00030), gold)
    for side in (-1, 1):
        ellipsoid((side*.00029, .00108, .00053), (.00020, .00025, .00020), red)
        wire((side*.00013,.00127,.00045),(side*.00028,.00155,.00025),.000025,dark)
        for j in range(3):
            a = (side*.00025, .00055-j*.00037, .00030)
            b = (side*.00064, .00065-j*.00058, .00013)
            c = (side*.00102, .00095-j*.00083, .000035)
            wire(a, b, .000055, dark)
            wire(b, c, .000045, dark)
        width, length = ((.00038,.00105) if not wing else (.00017,.00028))
        center = (side*(.00051 if not wing else .00042), -.00031 if not wing else .00010, .00072)
        ellipsoid(center, (width, length, .000026), membrane)
        for offset in (-.35, .35):
            wire((side*.00023,.00050,.00075),
                 (center[0]+offset*width,center[1]-.80*length,.00075),.000025,(48,58,65,255))
    # Dark abdominal bands follow the curved dorsal surface.
    for y in (-.00095,-.00066,-.00037):
        wire((-.00027,y,.00064),(.00027,y,.00064),.000028,dark)
    return model


if __name__ == '__main__':
    for i in range(8):
        fly((i>>2)&1,(i>>1)&1,i&1).export(DEST/f'fly_{i}.glb')
