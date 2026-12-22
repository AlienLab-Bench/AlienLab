"""CL original apparatus meshes, metres / z-up, CC0-1.0."""
from pathlib import Path
import numpy as np
from alienlab.kit import lathe_mesh

HERE = Path(__file__).resolve().parent
# Rounded transparent bottle with a narrow, pressure-sealed mouth.
profile = [(0, 0), (.073, 0), (.083,.008), (.086,.024), (.086,.218),
           (.081,.238), (.061,.257), (.028,.268), (.026,.278), (.026,.299),
           (.023,.299), (.023,.278), (.025,.270), (.059,.254), (.078,.235),
           (.083,.216), (.083,.025), (.080,.012), (.071,.004), (0,.004)]
lathe_mesh(profile, 96).export(HERE/'cloud_bottle.glb')
# Polished cold cup has a flat base and rolled rim; a separate dynamic film is used.
profile=[(0,0),(.044,0),(.047,.003),(.054,.100),(.056,.104),(.055,.108),
         (.052,.108),(.051,.103),(.045,.006),(0,.006)]
lathe_mesh(profile, 96).export(HERE/'cold_cup.glb')
