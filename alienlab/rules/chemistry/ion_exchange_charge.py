"""Charge-equivalent release on the ion-exchange teaching column."""
from alienlab.core.rules import rule


@rule("chemistry/ion_exchange_charge")
def exchange(species, n_mmol, *, vanadyl_charge=2.0):
    """Return released H equivalents in mmol.

    Harris Experiment 26: an H-form sulfonate resin releases one proton
    per bound positive charge. NaOH has zero net acid after its hydroxide
    neutralizes the proton released by sodium. The counterfactual changes
    only the VO exchange stoichiometry, leaving Na and Fe controls intact.
    """
    return n_mmol * {"Na": 1.0, "Fe": 3.0, "VO": vanadyl_charge,
                     "NaOH": 0.0}[species]
