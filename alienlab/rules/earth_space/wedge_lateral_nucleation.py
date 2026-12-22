"""First pure-sand thrust adjacent to the silicone domain."""
from alienlab.core.rules import rule

@rule('earth_space/wedge_lateral_nucleation')
def nucleation(length_cm, cover_ratio, *, positions=None):
    """Source reference: 15 cm from the wall in a 60 cm model at 5 cm shortening."""
    table = {'thin': .25, 'equal': .25}
    if positions is not None:
        table.update(positions)
    return length_cm * table['thin' if cover_ratio < 1 else 'equal']
