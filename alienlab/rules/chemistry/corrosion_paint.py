"""Local corrosion at paint defects (Göttingen corrosion PDF pp. 1–3)."""
from alienlab.core.rules import rule


@rule("chemistry/corrosion_paint")
def paint(first_min, second_min, defect_fraction, *, latent_spread=False,
          spread_multiplier=6.0, conditioning_min=10.0, defect_exponent=1.0):
    """Return effective bare-iron minutes and affected length fraction.

    Textbook intact paint protects all but the original defect. The shifted
    first-bath intermediate leaves the first photograph normal but spreads
    genuine corrosion under intact paint when the bath is renewed. Numerical
    spread and conditioning parameters are CL approximations, not source data.
    The optional defect exponent changes the normalized notch power around
    the manual's 0.1 reference; exponent 1 leaves old arithmetic unchanged.
    """
    if defect_exponent != 1.0:
        defect_fraction = 0.1 * (defect_fraction / 0.1) ** defect_exponent
    post_fraction = defect_fraction
    if latent_spread:
        spread = min(1.0, defect_fraction * spread_multiplier) - defect_fraction
        post_fraction += spread * min(first_min / conditioning_min, 1.0)
    return {
        "effective_min": defect_fraction * first_min + post_fraction * second_min,
        "extent_fraction": post_fraction if second_min > 0 else defect_fraction,
    }
