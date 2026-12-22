"""Mapping of a diffraction minimum's order to its angular phase."""
from alienlab.core.rules import rule


@rule("physics/single_slit_hair_orders")
def single_slit_hair_orders(order, *, onset_order=3., outer_step=1.):
    """Return effective order, including a continuous extension between minima.

    Textbook adjacent integer minima are equally spaced in sin(theta).
    """
    if order <= onset_order:
        return float(order)
    return onset_order + outer_step * (order - onset_order)
