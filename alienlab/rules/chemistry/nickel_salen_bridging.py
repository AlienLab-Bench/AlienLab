"""Nickel demand of the ligand during complex formation."""
from alienlab.core.rules import rule


@rule("chemistry/nickel_salen_bridging")
def bridging(concentration_M, *, bridge_strength=0.0, concentration_scale_M=0.1, concentration_slope=0.0,
             nickel_per_ligand=1.0):
    """Return Ni/active-ligand; textbook Ni(salen) has one nickel per ligand.

    The counterfactual same-color bridged phase adds a continuous concentration
    dependence, distinguishable by a dilution series.
    """
    if nickel_per_ligand != 1.0:
        return nickel_per_ligand
    # Linear concentration dependence.
    if concentration_slope != 0.0:
        return 1.0 + concentration_slope * concentration_M
    return 1.0 + bridge_strength * concentration_M / (concentration_M + concentration_scale_M)
