from alienlab.core.rules import rule

@rule('chemistry/ps_dielectric')
def ps_dielectric(*, epsilon_ps=2.46):
    """PS relative permittivity, source p.130: 2.46."""
    return epsilon_ps
