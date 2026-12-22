"""Long thin threads indicate appreciable plastic clay (UPC Practice 1, §5.1)."""
from alienlab.core.rules import rule


@rule('earth_space/soil_consistency_thread')
def limit_mm(diameter_mm, consistency_index, clay_fraction, *, middle_factor=1.0):
    """Maximum intact thread length in the controlled rolling fixture.

    The aspect ratio 40 quantifies the source's qualitative long-thread
    observation for this fixture, rather than claiming a universal soil value.
    The prepared mixtures require at least 30% plastic clay and 0 < IC < 1
    to sustain a long thread. Otherwise only a short piece (aspect ratio 4)
    can remain intact. These numerical cutoffs are fixture specifications.
    """
    if clay_fraction < 0.3 or not 0 < consistency_index < 1:
        return 4.0 * diameter_mm
    factor = middle_factor if 0.3 <= consistency_index <= 0.7 else 1.0
    return 40.0 * diameter_mm * factor
