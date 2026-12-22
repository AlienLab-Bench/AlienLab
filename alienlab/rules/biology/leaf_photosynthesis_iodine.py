"""Iodine complex colour for starch-positive and starch-negative tissue."""
from alienlab.core.rules import rule


@rule('biology/leaf_photosynthesis_iodine')
def evaluate(starch, *, color_map=None):
    """Textbook: starch stains blue-black; a negative test is yellow-brown."""
    if color_map is None:
        color_map = {'positive': 'blue-black', 'negative': 'yellow-brown'}
    return color_map['positive' if starch else 'negative']
