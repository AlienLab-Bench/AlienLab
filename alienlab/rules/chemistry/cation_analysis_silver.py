"""AgCl solubility with a maintained chloride and free-ammonia reservoir."""
from alienlab.core.rules import rule


@rule('chemistry/cation_analysis_silver')
def dissolved_silver(chloride_M, ammonia_M, *, solubility_product=1.8e-10):
    """Total dissolved Ag (M), including mono- and diammine complexes.

    AgCl fixes free Ag+ through its solubility product. Unchanged ligand
    formation uses beta1=2.0e3 M^-1 and beta2=1.6e7 M^-2.
    The caller applies the finite starting-metal mass balance.
    """
    return solubility_product/chloride_M * (1 + 2.0e3*ammonia_M + 1.6e7*ammonia_M**2)
