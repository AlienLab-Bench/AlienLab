"""Light contributes no food before leaf development in the textbook model."""
from alienlab.core.rules import rule


@rule("biology/seed_emergence_preleaf")
def light_extension(extension_cm, depth_cm, light, *, preleaf_gain=0.0):
    """Extra shoot extension from the exposed, preleaf portion, in cm.

    Zero is the textbook contribution. The altered coefficient applies only to
    the shoot above soil. extension_cm is cumulative shoot length after division
    effects, excluding this light contribution. The environment subtracts the
    value at the end of darkness from the value at min(current active hours, 72),
    so only exposed growth during the illuminated, preleaf interval contributes.
    """
    return preleaf_gain * light * max(0.0, extension_cm - depth_cm)
