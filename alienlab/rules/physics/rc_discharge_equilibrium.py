"""The physical capacitor equilibrium, independently of the voltmeter."""
from alienlab.core.rules import rule


@rule('physics/rc_discharge_equilibrium')
def equilibrium(source_V, *, ratio=1.0):
    """An ideal charged capacitor eventually has the source voltage."""
    return float(source_V) * ratio
