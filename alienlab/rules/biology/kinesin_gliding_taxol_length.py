"""Length after stabilized-filament preparation and delayed lattice response."""

from alienlab.core.rules import rule


@rule("biology/kinesin_gliding_taxol_length")
def taxol_length(initial_length_um, taxol_exposure_uM_min, elapsed_s, *,
                 delayed_damage=False, lag_s=60.0,
                 damage_per_uM_min_s=0.000025, untreated_rate_um_s=0.5,
                 stabilized_rate_um_s=0.0):
    """Remaining contour length, in micrometres.

    Textbook taxol treatment stabilizes the lattice. Without taxol, GDP
    microtubules depolymerize rapidly after free tubulin is removed. Loss is
    counted from loading. In the counterfactual state, prior
    taxol dose establishes a latent depolymerization rate expressed after
    loading; every initial filament has the same length and brightness.
    stabilized_rate_um_s changes only the stabilized lattice shortening rate,
    without the original dose-dependent delayed transformation.
    Kinetic coefficients are simulator normalizations, not source measurements.
    """
    if taxol_exposure_uM_min <= 0:
        loss = untreated_rate_um_s * max(0.0, elapsed_s)
    elif delayed_damage:
        loss = (damage_per_uM_min_s * taxol_exposure_uM_min
                * max(0.0, elapsed_s - lag_s))
    elif stabilized_rate_um_s != 0.0:
        loss = stabilized_rate_um_s * max(0.0, elapsed_s)
    else:
        loss = 0.0
    return float(max(0.0, initial_length_um - loss))
