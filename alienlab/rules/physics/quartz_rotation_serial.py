"""Composition of two co-propagating, same-handed quartz rotations."""
import numpy as np

from alienlab.core.rules import rule


@rule("physics/quartz_rotation_serial")
def serial_rotation(first_deg, second_deg, *, coupling=0.0, threshold_deg=20.0):
    """Return the signed total rotation of two co-propagating quartz sections.

    Textbook: coupling=0 adds the signed rotations exactly. Nonzero coupling
    adds a continuous term once the magnitude of the second rotation exceeds
    threshold_deg. For same-handed sections the extra term follows the sign
    of first_deg, preserving handedness. These are serial sections, not an
    ordinary reflected return path through reciprocal quartz.
    """
    first = np.asarray(first_deg, dtype=float)
    second = np.asarray(second_deg, dtype=float)
    return first + second + coupling * first * np.maximum(np.abs(second) - threshold_deg, 0.0) / 180.0
