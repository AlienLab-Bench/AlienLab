"""Independent fluoride-triggered EDTA exchange branch."""
from alienlab.core.rules import rule


@rule("chemistry/iron_edta_fluoride")
def exchange_fraction(fluoride_M, free_edta_M, *, exchange_amplitude=0.0,
                      retention_factor=None):
    """Return the additional fraction of chelated iron released by fluoride.

    Textbook comparison retains the chelate: amplitude is zero. The shifted
    branch is q = amplitude*[F]/([F]+[EDTA_free]), with concentrations mol/L;
    it is absent when fluoride is absent, independently of water equilibrium.
    An optional fixed retention factor instead changes only the proportion
    retained in the fluoride comparison: bound_after = factor * bound_before.
    Omitting it preserves the original concentration-dependent branch exactly.
    """
    if fluoride_M == 0.0:
        return 0.0
    if retention_factor is not None:
        return 1.0 - retention_factor
    return exchange_amplitude * fluoride_M / (fluoride_M + free_edta_M)
