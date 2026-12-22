"""Original metre-scale powder-camera housings; CL project, CC0-1.0."""
from pathlib import Path
import numpy as np
import trimesh

HERE = Path(__file__).parent


def box(size, center, color):
    mesh = trimesh.creation.box(size)
    mesh.apply_translation(center)
    mesh.visual.face_colors = color
    return mesh


def cylinder(radius, length, center, color):
    mesh = trimesh.creation.cylinder(radius=radius, height=length, sections=64)
    mesh.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2, [0, 1, 0]))
    mesh.apply_translation(center)
    mesh.visual.face_colors = color
    return mesh


def build():
    tube = [cylinder(.078, .24, (0, 0, .18), [182, 190, 183, 255]),
            box((.21, .18, .035), (0, 0, .0175), [49, 57, 61, 255]),
            box((.11, .09, .09), (0, 0, .075), [84, 93, 93, 255]),
            cylinder(.029, .16, (.18, 0, .18), [69, 78, 82, 255])]
    for x in np.linspace(-.11, -.04, 6):
        tube.append(cylinder(.083, .005, (x, 0, .18), [62, 67, 68, 255]))
    tube.append(cylinder(.032, .009, (.255, 0, .18), [179, 143, 63, 255]))
    trimesh.Scene(tube).export(HERE / "xray_tube.glb")
    detector = [box((.036, .27, .27), (0, 0, .17), [55, 64, 68, 255]),
                box((.009, .235, .235), (-.023, 0, .17), [107, 121, 127, 255]),
                box((.06, .08, .05), (0, 0, .025), [95, 105, 108, 255])]
    for y in (-.12, .12):
        for z in (.05, .29):
            detector.append(cylinder(.004, .011, (-.029, y, z), [157, 162, 165, 255]))
    trimesh.Scene(detector).export(HERE / "flat_detector.glb")


if __name__ == "__main__":
    build()
