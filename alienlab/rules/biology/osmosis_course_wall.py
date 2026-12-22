from alienlab.core.rules import rule

@rule('biology/osmosis_course_wall')
def wall(previous_uptake, volume_ratio, *, latent_weakening=False, rupture_expansion=0.2):
    """Textbook walls prevent osmotic rupture. A weakened wall fails on real stretch.

    First uptake leaves the visible wall intact. After restoration, weakened
    cells fail at slightly different fractional volume expansions.
    """
    if latent_weakening and previous_uptake:
        return sum(volume_ratio - 1 < rupture_expansion * (0.75 + i / 22) for i in range(12))
    return 12
