"""Initiation and emergence of shoot branches, Table 3."""
from alienlab.core.rules import rule
from .orchid_response_surface import surface


@rule('biology/orchid_shoot_branching')
def shoot_branching(BA_mg_L, NAA_mg_L, days, *, single_hormone_active_fraction=1.):
    points = [(0., 0.), (.25, 0.), (.5, 1.), (1., 1.), (0., .5)]
    initiated = surface((BA_mg_L, NAA_mg_L), list(zip(points, [2.7, 3.4, 2.5, 4., 3.9])))
    single = (BA_mg_L > 0) != (NAA_mg_L > 0)
    active = single_hormone_active_fraction if single else 1.
    return {'primordia_per_plant': initiated,
            'branches_per_plant': initiated * active * days / 35.}
