"""Two-interface refraction for the prism-dispersion laboratory."""
from math import asin, degrees, isfinite, radians, sin

from alienlab.core.rules import rule


def _internal_sum(incidence_deg: float, emergence_deg: float, n: float,
                  sine_exponent: float) -> float:
    terms = (sin(radians(incidence_deg)) ** sine_exponent / n,
             sin(radians(emergence_deg)) ** sine_exponent / n)
    return sum(degrees(asin(min(1.0, max(0.0, term)))) for term in terms)


@rule("physics/prism_dispersion_interface")
def interface(n: float, apex_deg: float, asymmetry_deg: float = 0.0, *,
              sine_exponent: float = 1.0) -> tuple[float, float]:
    """Return the base refractive (incidence, emergence) angles in degrees.

    The internal angles add to the apex angle and obey
    sin(external)**sine_exponent = n*sin(internal).  The textbook
    exponent is one; the textbook turning path is symmetric. Additional exit
    wavefront laws compose with this base emergence before any exit relay
    observes it; this theoretical intermediate is not itself a photograph.
    """
    n, apex_deg, asymmetry_deg = map(float, (n, apex_deg, asymmetry_deg))
    if not all(isfinite(v) for v in (n, apex_deg, asymmetry_deg, sine_exponent)):
        raise ValueError("Optical inputs must be finite.")
    if n < 1.0 or not 0.0 < apex_deg < 90.0 or sine_exponent <= 0.0:
        raise ValueError("Use n >= 1, an apex between 0 and 90 degrees, and a positive exponent.")
    half_difference = asymmetry_deg / 2.0
    lower, upper = abs(half_difference), 90.0 - abs(half_difference)
    if lower >= upper:
        raise ValueError("The external path cannot satisfy this angular difference.")

    def total(mean_deg: float) -> float:
        return _internal_sum(mean_deg + half_difference,
                             mean_deg - half_difference, n, sine_exponent)

    if total(lower) > apex_deg + 1e-10 or total(upper) < apex_deg - 1e-10:
        raise ValueError("No transmitted turning path exists for these inputs.")
    for _ in range(72):
        middle = (lower + upper) / 2.0
        if total(middle) < apex_deg:
            lower = middle
        else:
            upper = middle
    mean_deg = (lower + upper) / 2.0
    return mean_deg + half_difference, mean_deg - half_difference


def inverse_from_deviation(delta_deg: float, apex_deg: float,
                           asymmetry_deg: float = 0.0, *,
                           sine_exponent: float = 1.0) -> float:
    """Invert a deviation after independently measured directional shifts are removed.

    This helper uses the same two-interface relation as ``interface`` and
    permits n below one when auditing an incorrectly interpreted observation.
    """
    if not all(isfinite(float(v)) for v in
               (delta_deg, apex_deg, asymmetry_deg, sine_exponent)):
        raise ValueError("Optical inputs must be finite.")
    if not 0.0 < apex_deg < 90.0 or sine_exponent <= 0.0:
        raise ValueError("Use an apex between 0 and 90 degrees and a positive exponent.")
    incidence_deg = (delta_deg + apex_deg + asymmetry_deg) / 2.0
    emergence_deg = (delta_deg + apex_deg - asymmetry_deg) / 2.0
    if not (0.0 <= incidence_deg <= 90.0 and 0.0 <= emergence_deg <= 90.0):
        raise ValueError("External angles must lie between 0 and 90 degrees.")
    lower = max(sin(radians(incidence_deg)) ** sine_exponent,
                sin(radians(emergence_deg)) ** sine_exponent, 1e-12)
    upper = max(2.0, 2.0 * lower)
    while _internal_sum(incidence_deg, emergence_deg, upper, sine_exponent) > apex_deg:
        upper *= 2.0
    if _internal_sum(incidence_deg, emergence_deg, lower, sine_exponent) < apex_deg - 1e-10:
        raise ValueError("No refractive index satisfies these external angles.")
    for _ in range(72):
        middle = (lower + upper) / 2.0
        if _internal_sum(incidence_deg, emergence_deg, middle, sine_exponent) > apex_deg:
            lower = middle
        else:
            upper = middle
    return (lower + upper) / 2.0
