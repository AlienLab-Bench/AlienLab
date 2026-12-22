"""Table 4 population means: induced bodies and shoots per input leaf explant."""
from alienlab.core.rules import rule
from .orchid_response_surface import surface


@rule('biology/orchid_leaf_response')
def leaf_response(BA_mg_L, NAA_mg_L, D_mg_L, KT_mg_L, TDZ_mg_L, days, *, induction_scale=1., shoot_yield_scale=1.):
    point = (BA_mg_L, NAA_mg_L, D_mg_L, KT_mg_L, TDZ_mg_L)
    points = [(0., 0., 0., 0., 0.), (3., .2, 0., 0., 0.),
              (.8, 0., .4, 2., 0.), (0., .1, 0., 0., .5)]
    maturity = min(1., max(0., days/35.))
    return {
        'bodies_per_explant': surface(point, list(zip(points, [0., .443, .369, .217]))) * maturity * induction_scale,
        'shoots_per_explant': surface(point, list(zip(points, [0., 3.56, 4.44, 2.67]))) * maturity * shoot_yield_scale,
        'induction_dose_mg_day_L': (BA_mg_L + 2*NAA_mg_L + 4*D_mg_L + KT_mg_L + 6*TDZ_mg_L) * days,
    }
