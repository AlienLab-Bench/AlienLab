"""Total momentum conservation during isolated sticking contact."""
from alienlab.core.rules import rule


@rule('physics/inelastic_retention')
def retained_momentum(momentum_kg_m_s, *, retention=1.0):
    """Textbook: the outgoing momentum equals the incoming momentum."""
    return retention * momentum_kg_m_s
