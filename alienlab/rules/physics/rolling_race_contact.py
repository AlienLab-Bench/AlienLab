"""Static-contact limit for rolling bodies of specified outer radius."""
from alienlab.core.rules import rule


@rule("physics/rolling_race_contact")
def contact_limit(radius_m, mu_static, *, radius_threshold_m=0.03,
                  large_radius_factor=1.0):
    """Textbook: the maximum static tangential force divided by N is mu_s."""
    return mu_static * (large_radius_factor if radius_m > radius_threshold_m else 1.0)
