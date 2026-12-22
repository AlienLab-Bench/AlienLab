"""CO2 independence of artificial-acceptor photoreduction."""
from alienlab.core.rules import rule


@rule('biology/hill_carbon_independence')
def carbon_gate(carbon_mM, lit_seconds, *, carbon_dependent=False,
                induction_s=120., carbon_saturation_mM=4., carbon_exponent=0.):
    """Textbook: the Hill reaction can evolve oxygen without carbon dioxide.

    The optional exponent changes its constant CO2 factor to a single power law.
    """
    if carbon_exponent != 0.:
        return (carbon_mM / carbon_saturation_mM) ** carbon_exponent
    if carbon_dependent and lit_seconds >= induction_s:
        return min(1., carbon_mM / carbon_saturation_mM)
    return 1.
