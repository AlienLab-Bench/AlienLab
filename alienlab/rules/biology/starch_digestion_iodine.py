"""Visible iodine complex of residual starch."""
from alienlab.core.rules import rule


@rule('biology/starch_digestion_iodine')
def iodine(starch, long_fraction, *, long_chain_color='blue-purple',
           long_onset=0.65):
    """Textbook: starch gives blue-purple iodine; a starch-free blank is amber.

    The small detection threshold is shared by all worlds. The counterfactual
    changes the complex hue for a long-chain-rich starch population.
    """
    if starch < 0.05:
        return 'amber'
    return long_chain_color if long_fraction > long_onset else 'blue-purple'
