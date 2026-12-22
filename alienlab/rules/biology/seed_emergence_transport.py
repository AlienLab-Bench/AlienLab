"""Reserve products reach the embryo in the textbook seed."""
from alienlab.core.rules import rule


@rule("biology/seed_emergence_transport")
def delivered_extension(extension_cm, seed_length_cm, *, late_delivery=1.0,
                        root=False, root_ratio=1.5):
    """Transport-supported extension in cm.

    At free water the batch allocates 1.5 cm of root per centimetre of
    dark-grown reserve-supported shoot.
    Textbook transport remains complete. The altered delivery fraction applies
    after the root-equivalent extension reaches 2.5 seed lengths.
    The optional root output applies the batch's root/shoot allocation constant
    to the supplied extension, which already accounts for root water sensitivity.
    """
    if root:
        return root_ratio * extension_cm
    threshold_cm = 2.5 * seed_length_cm / 1.5
    return min(extension_cm, threshold_cm) + late_delivery * max(0.0, extension_cm - threshold_cm)
