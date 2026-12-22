"""Spring constitutive law in the torque-equilibrium laboratory."""
import math

from alienlab.core.rules import rule


@rule("physics/torque_equilibrium_spring")
def extension(force_N, stiffness_N_m, beta_deg, *, oblique_threshold_deg=30.0,
              oblique_exponent=1.0, reference_extension_m=0.03,
              orientation_exponent=0.0):
    """Return extension x (m). Textbook Hooke law is F = k*x at every orientation.

    Above the orientation threshold, invert F = k*x*(x/x0)**(p-1).
    beta_deg is measured from the vertical; x0 is a reference extension in m.
    An optional continuous orientation factor changes F=k*x to
    F=k*x*cos(beta)**q when the oblique exponent retains its textbook value.
    """
    if not math.isfinite(force_N) or force_N < 0:
        raise ValueError("force_N must be finite and nonnegative.")
    if not math.isfinite(stiffness_N_m) or stiffness_N_m <= 0:
        raise ValueError("stiffness_N_m must be finite and positive.")
    if not math.isfinite(beta_deg) or not 0 <= beta_deg <= 90:
        raise ValueError("beta_deg must be finite and between 0 and 90 degrees.")
    if not math.isfinite(oblique_threshold_deg) or not 0 <= oblique_threshold_deg <= 90:
        raise ValueError("oblique_threshold_deg must be finite and between 0 and 90 degrees.")
    if not math.isfinite(oblique_exponent) or oblique_exponent <= 0:
        raise ValueError("oblique_exponent must be finite and positive.")
    if not math.isfinite(reference_extension_m) or reference_extension_m <= 0:
        raise ValueError("reference_extension_m must be finite and positive.")
    exponent = oblique_exponent if beta_deg > oblique_threshold_deg else 1.0
    result = reference_extension_m * (force_N / (stiffness_N_m * reference_extension_m)) ** (1.0 / exponent)
    if orientation_exponent != 0.0:
        result /= math.cos(math.radians(beta_deg)) ** orientation_exponent
    return result
