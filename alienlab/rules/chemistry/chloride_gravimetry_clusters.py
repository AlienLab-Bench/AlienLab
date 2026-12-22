"""Additional silver-chloride cluster mass above a mother-liquor onset."""
from alienlab.core.rules import rule


@rule("chemistry/chloride_gravimetry_clusters")
def clusters(base_mass_g, chloride_M, *, cluster_slope=0.0, onset_M=0.04):
    """Return additional grams; textbook mass is linear, so this term is zero.

    cluster_slope is in L/mol. The continuous concentration-dependent excess
    is separate from water and nitrate retained during washing.
    """
    return base_mass_g * cluster_slope * max(0.0, chloride_M - onset_M)
