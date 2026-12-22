"""DCPIP state-to-colour correspondence and fixed-path mixture colour."""
from alienlab.core.rules import rule


PALETTE = {
    'blue': (.025, .08, .65),
    'colorless': (.88, .92, .88),
    'yellow': (.85, .62, .025),
}


@rule('biology/hill_carbon_colour')
def colour(reduced_fraction, *, states=None):
    """Textbook: oxidized DCPIP is blue and reduced DCPIP is colourless.

    The RGB mixture is the laboratory's same-path visual comparison model;
    fractions identify the coloured contributions, not measured RGB numbers.
    """
    states = {'oxidized': 'blue', 'reduced': 'colorless'} if states is None else states
    oxidized = PALETTE[states['oxidized']]
    reduced = PALETTE[states['reduced']]
    f = reduced_fraction
    return {
        'rgb': [(1. - f) * a + f * b for a, b in zip(oxidized, reduced)],
        'blue_fraction': 1. - f,
        'yellow_fraction': f if states['reduced'] == 'yellow' else 0.,
    }
