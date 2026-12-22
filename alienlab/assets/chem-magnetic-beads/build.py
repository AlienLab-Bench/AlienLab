"""Rebuild the original unit grain used for ray-traced microscope instances (CC0)."""
from pathlib import Path
import trimesh

folder=Path(__file__).resolve().parent
trimesh.creation.icosphere(subdivisions=2,radius=1.).export(folder/'grain.glb')
