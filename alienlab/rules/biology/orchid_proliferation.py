"""New protocorms per competent founder, Table 2; linear local time extension."""
from alienlab.core.rules import rule
from .orchid_response_surface import surface


@rule('biology/orchid_proliferation')
def proliferation(salts, BA_mg_L, NAA_mg_L, days, *, b5_relative_to_ms=5.3/4.1, time_exponent=1.):
    points = [(0., 0.), (0., .5), (.2, .5), (.5, .2)]
    values = [1.4, 3.4, 4.4, 5.3] if salts == 'B5' else [1.3, 2.3, 3.3, 4.1]
    count = surface((BA_mg_L, NAA_mg_L), list(zip(points, values)))
    if salts == 'B5':
        count *= b5_relative_to_ms / (5.3/4.1)
    # Preserve the original arithmetic for every existing world.
    if time_exponent == 1.:
        return count * days / 35.
    return count * (days / 35.) ** time_exponent
