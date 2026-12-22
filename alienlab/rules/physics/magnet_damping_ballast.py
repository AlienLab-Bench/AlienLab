"""Terminal-force balance for a magnet carrying nonmagnetic ballast."""
from alienlab.core.rules import rule


@rule('physics/magnet_damping_ballast')
def ballast(ballast_fraction, *, threshold=0.4, excess=0.0):
    """Return F_brake/(m*g) at terminal speed, using the true total mass.

    Newton's textbook force balance gives one at every ballast fraction.
    The counterfactual changes this relation above the specified fraction;
    it does not change the mass read by the balance.
    """
    return 1.0 + excess * ballast_fraction if ballast_fraction > threshold else 1.0
