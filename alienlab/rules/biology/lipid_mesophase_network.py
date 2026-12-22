"""Connectivity of reconstituted monoolein bilayers and regional coarsening."""
from alienlab.core.rules import rule


@rule('biology/lipid_mesophase_network')
def network(days, growth_um, *, continuous=True):
    """Textbook: a continuous bilayer shares material between regions.

    The cube-root growth law is an explicit teaching-model convention. Isolated
    domains have different finite pools, while their initial transparency is unchanged.
    """
    if continuous:
        length = growth_um * max(0., days) ** (1 / 3)
        return dict(west_um=length, east_um=length, shape='needles')
    return dict(west_um=.65 * growth_um * min(max(0., days), 1.5) ** (1 / 3),
                east_um=1.25 * growth_um * min(max(0., days), 2.4) ** (1 / 3),
                shape='plates')
