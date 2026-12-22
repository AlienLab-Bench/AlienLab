"""Optical-order law for the Newton-rings environment."""
from alienlab.core.rules import rule


@rule("physics/newton_rings_order")
def optical_order(order, *, exponent=1.0):
    """Return optical order; textbook ring squared radius is linear in order.

    ``order`` may be a nonnegative continuous coordinate at a dark-band edge.
    The reference order is one, so the counterfactual exponent is dimensionless.
    """
    return order ** exponent
