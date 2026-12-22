"""Stability of an already-developed iron–phenanthroline solution."""

from math import exp

from alienlab.core.rules import rule


@rule("chemistry/iron_colorimetry_storage")
def storage(absorbance, citrate_mL, age_min, *, decay_per_min=0.0):
    """Return absorbance after storage; textbook colour remains stable."""
    if citrate_mL >= 3.5:
        return absorbance * exp(-decay_per_min * age_min)
    return absorbance
