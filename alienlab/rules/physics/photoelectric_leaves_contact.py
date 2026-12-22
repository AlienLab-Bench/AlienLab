"""Steel-wool contact area and electroscope discharge."""
from alienlab.core.rules import rule


@rule("physics/photoelectric_leaves_contact")
def factor(material, contact_fraction, remounted=False, *,
           reverse_after_remount=False, turning_fraction=0.6, contact_exponent=None):
    """Textbook flattening of steel wool increases its conducting contact and rate.

    The optional exponent replaces the linear contact response for steel wool.
    """
    if material != "steel_wool":
        return 1.0
    rate = contact_fraction
    if contact_exponent is not None:
        rate = contact_fraction ** contact_exponent
    if reverse_after_remount and remounted and contact_fraction > turning_fraction:
        rate *= (turning_fraction / contact_fraction) ** 2
    return rate
