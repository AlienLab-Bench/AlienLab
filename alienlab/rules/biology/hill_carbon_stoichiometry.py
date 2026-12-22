"""Hill acceptor-reduction / oxygen stoichiometry."""
from alienlab.core.rules import rule


@rule('biology/hill_carbon_stoichiometry')
def oxygen(reduced_umol, *, acceptors_per_oxygen=2.):
    """Textbook 2 A + 2 H2O -> 2 AH2 + O2; return oxygen in micromoles."""
    return reduced_umol / acceptors_per_oxygen
