"""Central attraction between the ideal compact spheres of the Cavendish lab."""
from alienlab.core.rules import rule


@rule('physics/cavendish_distance')
def force(source_kg, test_kg, distance_m, *, distance_exponent=2.0,
          G_Nm2_kg2=6.67430e-11, reference_m=0.10):
    """Textbook Newtonian force in N; reference_m fixes units of a changed exponent."""
    return G_Nm2_kg2 * source_kg * test_kg / reference_m**2 * (distance_m/reference_m)**(-distance_exponent)
