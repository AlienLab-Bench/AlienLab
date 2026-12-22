"""Native side-chain charge contribution after SDS treatment."""
from alienlab.core.rules import rule


@rule("biology/protein_affinity_charge")
def protein_affinity_charge(native_charge, exchanged=False, exposure_mM=0, *, residual_fraction=0.0):
    """Return the side-chain contribution to relative gel migration.

    Textbook SDS masks native side-chain charge. The counterfactual retains
    a fraction only after imidazole release followed by buffer exchange.
    The factor 0.20 is a stated simulator migration scale, not a source value.
    """
    if exchanged and exposure_mM > 0:
        return 0.20 * native_charge * residual_fraction
    return 0.0
