"""Lossless normalized Jones propagation and linear-analyzer projection."""
import math
import cmath
from alienlab.core.rules import rule


@rule('physics/eom_jones')
def projected_power(input_deg, analyzer_deg, plate, plate_deg, halfwave_output_deg,
                    quarter_amplitude_ratio, crystal_deg, crystal_enabled, electric_phase_rad,
                    extra_cascade_phase_rad, fast_to_slow_amplitude, *, quarter_phase_rad=math.pi/2,
                    half_phase_rad=None, plate_thickness_ratio=1., quarter_thickness_exponent=None):
    """Propagate fields, then return analyzer power / incident power (Malus/Jones)."""
    def basis(angle):
        t=math.radians(angle)
        return math.cos(t), math.sin(t)
    def rotate(ex,ey,angle):
        c,s=basis(angle)
        return c*ex-s*ey, s*ex+c*ey
    ex,ey=basis(halfwave_output_deg if plate=='half' and half_phase_rad is None else input_deg)
    if plate=='quarter' or (plate=='half' and half_phase_rad is not None):
        fast,slow=rotate(ex,ey,-plate_deg)
        fast *= quarter_amplitude_ratio if plate=='quarter' else 1.
        phase=quarter_phase_rad if plate=='quarter' else half_phase_rad
        if plate=='quarter' and quarter_thickness_exponent is not None:
            phase *= plate_thickness_ratio**(quarter_thickness_exponent-1.)
        slow *= cmath.exp(1j*phase)
        norm=math.sqrt(abs(fast)**2+abs(slow)**2)
        ex,ey=rotate(fast/norm,slow/norm,plate_deg)
    if crystal_enabled:
        fast,slow=rotate(ex,ey,-crystal_deg)
        slow += fast_to_slow_amplitude*fast
        norm=math.sqrt(abs(fast)**2+abs(slow)**2)
        slow *= cmath.exp(1j*(electric_phase_rad+extra_cascade_phase_rad))
        ex,ey=rotate(fast/norm,slow/norm,crystal_deg)
    c,s=basis(analyzer_deg)
    return float(abs(c*ex+s*ey)**2)
