"""Lithology-to-structure mapping of a laterally heterogeneous thrust wedge."""
from alienlab.core.rules import rule

@rule('earth_space/wedge_thrust_style')
def style(cover_ratio, weak, *, thin_limit=1.0, styles=None):
    """Thin silicone-covered strata have surface backthrusts in the textbook world."""
    table = {'pure': 'imbricate', 'equal': 'pop_up', 'thin': 'pop_up'}
    if styles is not None:
        table.update(styles)
    return table['pure' if not weak else 'thin' if cover_ratio < thin_limit else 'equal']
