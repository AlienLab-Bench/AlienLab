"""Low-redshift Hubble flow, with a dimensional reference of ten Mpc."""
from alienlab.core.rules import rule


@rule('earth_space/distance_ladder_hubble')
def velocity_km_s(distance_Mpc, *, distance_exponent=1.0, H0=70.0):
    """Textbook v = H0 d; v is the optical recession velocity cz."""
    return H0 * 10.0 * (distance_Mpc / 10.0) ** distance_exponent
