"""Original CC0 millimetre-accurate printer frame and recovery-tray assets."""
from pathlib import Path
import trimesh

def box(center,extents):
 m=trimesh.creation.box(extents=extents);m.apply_translation(center);return m
p=Path(__file__).parent
frame=[box((0,0,.012),(.32,.28,.024))]
for x in (-.14,.14):frame.append(box((x,.08,.21),(.025,.035,.4)))
frame.append(box((0,.08,.40),(.305,.040,.035)))
frame.append(box((0,.08,.365),(.27,.012,.015)))
trimesh.util.concatenate(frame).export(p/'printer_frame.glb')
tray=[box((0,0,.001),(.052,.052,.002))]
for x in (-.026,.026):tray.append(box((x,0,.003),(.001,.052,.006)))
for y in (-.026,.026):tray.append(box((0,y,.003),(.052,.001,.006)))
trimesh.util.concatenate(tray).export(p/'recovery_tray.glb')
