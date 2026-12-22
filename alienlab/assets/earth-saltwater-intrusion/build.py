"""CL original sand microtexture; CC0-1.0. Run with the project's Python."""
from pathlib import Path
import numpy as np
from PIL import Image

rng = np.random.default_rng(1107)
grain = rng.normal(1, .13, (512, 512))
grain = np.clip(grain, .65, 1.3)
pixels = np.clip(grain[:, :, None] * np.array([190, 166, 119]), 0, 255).astype('uint8')
Image.fromarray(pixels).save(Path(__file__).with_name('sand.png'))
