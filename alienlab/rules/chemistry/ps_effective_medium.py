from alienlab.core.rules import rule

@rule('chemistry/ps_effective_medium')
def ps_effective_medium(epsilon_ps, concentration_pct, fill_fraction=.76, *, interface_coefficient=0., activation_pct=.25, concentration_coefficient=0.):
    """Source eq.2: linear PS/air mixture. Polarization forms on dense-film deposition.

    concentration_coefficient adds a linear slope without an activation threshold.
    """
    f = fill_fraction
    activation = min(1.,max(0.,(concentration_pct-activation_pct)/.10))
    return f*epsilon_ps+(1-f) + interface_coefficient*activation*f*(1-f) + concentration_coefficient*concentration_pct
