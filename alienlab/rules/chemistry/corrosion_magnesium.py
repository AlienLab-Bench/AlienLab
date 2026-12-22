"""Early magnesium protection and late weak iron signal, Göttingen PDF pp. 1–3."""
from alienlab.core.rules import rule


@rule("chemistry/corrosion_magnesium")
def magnesium(first_min, second_min, salt_factor, *,
              pairing_threshold=float("inf"), early_protection_min=10.0,
              late_fraction=0.15):
    """Return effective bare-iron minutes with magnesium contact.

    The source reports early protection followed by weak, late iron corrosion;
    it does not claim permanent protection. Ten minutes and 0.15 are CL teaching
    approximations. A shifted salt threshold removes the early protection by
    introducing a new magnesium ion pair.
    """
    total = first_min + second_min
    if salt_factor > pairing_threshold:
        return total
    return late_fraction * max(total - early_protection_min, 0.0)
