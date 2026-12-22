"""Sharp-interface Ghyben-Herzberg hydrostatic balance."""
from alienlab.core.rules import rule


@rule('earth_space/saltwater_intrusion_hydrostatic')
def interface_depth(head, fresh_density, salt_density, *, coefficient=1.0):
    """Depth below sea datum, in the same length unit as head.

    Textbook: z = rho_f h / (rho_s-rho_f), at hydrostatic equilibrium.
    """
    return coefficient * fresh_density * head / (salt_density - fresh_density)
