"""Shoot elongation with an independently addressable prior-BA state, Table 3."""
import math
from alienlab.core.rules import rule
from .orchid_response_surface import surface


@rule('biology/orchid_shoot_height')
def shoot_height(BA_mg_L, NAA_mg_L, days, prior_BA_mg_day_L=0., *,
                 ba_memory_scale_mg_day_L=math.inf, height_table_cm=(1.4,2.,4.8,2.,2.7)):
    points = [(0., 0.), (.25, 0.), (.5, 1.), (1., 1.), (0., .5)]
    height35 = surface((BA_mg_L, NAA_mg_L), list(zip(points, height_table_cm)))
    # Matched 1 cm seedlings enter this stage. Memory is latent at transfer and
    # expressed over the first fortnight, with no initial colour/size warning.
    memory = 1. / (1. + prior_BA_mg_day_L / ba_memory_scale_mg_day_L * min(1., days / 14.))
    return (1. + (height35 - 1.) * days / 35.) * memory
