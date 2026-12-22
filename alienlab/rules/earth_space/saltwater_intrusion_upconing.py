"""Point-sink upconing and the idealized one-third stability criterion."""
import math
from alienlab.core.rules import rule


@rule('earth_space/saltwater_intrusion_upconing')
def upconing(rate, clearance, conductivity, density_contrast, *, critical_ratio=1/3):
    """Consistent volume/time, length and conductivity units are required.

    The linearized point-sink rise is Q/(2 pi K delta d); the idealized
    stable branch terminates when rise/d reaches one third. The exact
    criterion is a declared idealization, not a universal field threshold.
    """
    scale = 2 * math.pi * conductivity * density_contrast * clearance ** 2
    ratio = rate / scale
    return {'rise': ratio * clearance, 'unstable': ratio >= critical_ratio,
            'critical_rate': critical_ratio * scale}
