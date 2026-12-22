"""Lower-state population retained by a completed field-free preparation."""
import math

from alienlab.core.rules import rule


@rule("physics/laser_dynamics_lower")
def lower(prep_ms, *, retained_fraction=0.0, onset_ms=0.3, build_ms=0.2,
          prepared_ratio=None):
    """Return the prepared ratio N2/N3.

    In the textbook four-level model lower-level relaxation is rapid and this
    ratio is zero. The preparation's upper-state fluorescence is unchanged;
    the retained lower population changes the next probe's net inversion.
    """
    # Optional single-step replacement of the textbook prepared ratio N2/N3=0.
    # The original duration-dependent branch is unchanged when omitted.
    if prepared_ratio is not None:
        return float(prepared_ratio)
    if prep_ms < 0 or build_ms <= 0:
        raise ValueError("Preparation must be nonnegative and build time positive.")
    elapsed = max(0.0, prep_ms - onset_ms)
    return retained_fraction * (1.0 - math.exp(-elapsed / build_ms))
