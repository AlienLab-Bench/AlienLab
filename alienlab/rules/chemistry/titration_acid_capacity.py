"""Conjugate-base formation versus hydroxide equivalents consumed."""
from alienlab.core.rules import rule


@rule('chemistry/titration_acid_capacity')
def titration_acid_capacity(*, extra_equivalents=0.0, activation_fraction=0.6,
                            fraction_exponent=None):
    """Piecewise-linear (deprotonated fraction, base equivalents) relation.

    A textbook monoprotic acid consumes one OH per HA. The shifted late
    intermediate consumes additional OH without a precipitate or colour change.
    The optional simple variant replaces only the exponent in q(f)=f by
    q(f)=f**fraction_exponent, without a knee or extra endpoint capacity.
    """
    if fraction_exponent is not None:
        return lambda fraction: fraction ** fraction_exponent
    return ((0.0, 0.0), (activation_fraction, activation_fraction), (1.0, 1.0 + extra_equivalents))
