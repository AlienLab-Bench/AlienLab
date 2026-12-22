"""Iron-colloid electrophoresis in the source's fixed electrode spacing."""
import math

from alienlab.core.rules import rule


@rule("chemistry/colloid_dialysis_charge")
def charge(voltage_V, time_min=5.0, *, reversal_voltage_V=None,
           mobility_mm_per_V_min=0.015, transition_width_V=2.0,
           voltage_exponent=1.0):
    """Return band displacement in mm; negative is toward the cathode.

    The textbook positive colloid moves toward the cathode throughout 10–20 V.
    Drift is proportional to field and time. At the 140 mm electrode spacing,
    the default mobility corresponds to 3.5e-8 m²/(V s).
    A shifted surface-state transition reverses the drift continuously.
    Independently, voltage_exponent changes only the exponent of V / 10 V.
    """
    direction = (-1.0 if reversal_voltage_V is None else
                 math.tanh((voltage_V - reversal_voltage_V) / transition_width_V))
    displacement = mobility_mm_per_V_min * voltage_V * time_min * direction
    # At exponent one, retain the original arithmetic in every old branch.
    if voltage_exponent == 1.0:
        return displacement
    return displacement * (voltage_V / 10.0) ** (voltage_exponent - 1.0)
