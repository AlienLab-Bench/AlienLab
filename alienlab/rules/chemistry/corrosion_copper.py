"""Copper contact accelerates iron corrosion (Göttingen PDF pp. 1–3)."""
from alienlab.core.rules import rule


@rule("chemistry/corrosion_copper")
def copper(coverage_fraction, *, suppression_threshold=1.0,
           suppressed_factor=0.25, acceleration=2.0, coverage_exponent=0.0):
    """Return the bare-iron rate multiplier for continuous copper contact.

    The source supplies the acceleration's direction; 2 is the CL teaching
    approximation at 20% coverage. With a fixed winding pitch, cathode area
    scales with covered length. In the cathodic-control limit, the added
    galvanic current scales with cathode area (Mansfeld, Corrosion 27, 1971).
    A shifted threshold activates a new suppressing interface at long coverage.
    The optional coverage exponent changes only the continuous coverage power,
    normalized at the textbook procedure's 0.2 contact fraction.
    """
    if coverage_fraction == 0:
        return 1.0
    if coverage_fraction > suppression_threshold:
        return suppressed_factor
    if coverage_exponent != 0.0:
        return acceleration * (coverage_fraction / 0.2) ** coverage_exponent
    return 1.0 + (acceleration - 1.0) * (coverage_fraction / 0.2)
