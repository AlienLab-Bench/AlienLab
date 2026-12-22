"""Generate the original CC0 sand microtexture used by the permeameter."""
from pathlib import Path
import numpy as np
from PIL import Image

rng=np.random.default_rng(104)
noise=rng.uniform(.62,1.12,(256,256,1))
pixels=np.clip(noise*np.array([195,155,93]),0,255).astype(np.uint8)
Image.fromarray(pixels).save(Path(__file__).with_name('sand.png'))
