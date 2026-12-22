"""Regenerate the original CC0 quartz-sand microtexture."""
from pathlib import Path
import numpy as np
from PIL import Image


if __name__ == '__main__':
    generator = np.random.default_rng(418)
    grain = np.clip(generator.normal(1, .12, (256, 256, 1)), .58, 1.25)
    pixels = (np.repeat(grain, 3, axis=2) / 1.25 * 255).astype('uint8')
    Image.fromarray(pixels).save(Path(__file__).with_name('sand_grains.png'))
