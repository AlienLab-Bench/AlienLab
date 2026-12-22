"""Shared topology and mechanical response of a spheroid-derived membrane."""
import math
from alienlab.core.rules import rule


@rule('biology/spheroid_sheet_structure')
def structure(core, surface, bridge_maturity, matrix_maturity, adhesion,
              retained=True, released=False, damage_opening_um=0., *,
              gap_scale_um=500., adhesion_limit=.12, load_maturity=.96,
              minimum_tear_um=20., completion_tolerance=1e-12,
              domain_width_um=700., load_span_mm=4., fracture_drop_mm=.8):
    """Propagate precursor defects and irreversible tears through one tissue state.

    Source anchors: connected spheroids must actually fuse before a membrane can
    transmit load; sufficient matrix permits handling; careful mesh removal must
    leave a continuous specimen. Gap sizes, the loading tolerance and the abrupt
    peel-yield threshold are documented simulator/fixture conventions, not extra
    counterfactual claims. Every positive through-gap remains a structural defect.
    """
    c, s, b, m, a, damage = map(float, (core, surface, bridge_maturity,
                                     matrix_maturity, adhesion, damage_opening_um))
    if not all(math.isfinite(v) for v in (c, s, b, m, a, damage)):
        raise ValueError('Tissue states must be finite.')
    if not all(0 <= v <= 1 for v in (c, s, b, m)) or min(a, damage) < 0:
        raise ValueError('Maturities must be between zero and one; damage must be nonnegative.')
    if not 0 <= completion_tolerance < 1e-6 or gap_scale_um <= 0 or minimum_tear_um <= 0:
        raise ValueError('Use a positive gap scale and microscopic floating-point tolerance.')

    def gap(value):
        return 0. if 1-value <= completion_tolerance else (1-value)*gap_scale_um

    core_gap = gap(c)
    interface_gap = gap(min(s, b)) if retained else gap_scale_um
    if released and a > adhesion_limit:
        damage = max(damage, min(gap_scale_um, max(minimum_tear_um,
                                                  (a-adhesion_limit)*gap_scale_um)))
    opening = max(core_gap, interface_gap, damage)
    connected = opening == 0.
    # A representative section has three touching spheroid domains. Cut their
    # interiors and interfaces according to the SAME gaps used for topology.
    # Merge touching ranges before drawing, so no artificial mesh seam remains.
    width = domain_width_um/1000
    domains = []
    for i in range(3):
        center = (i-1)*(width+interface_gap/1000)
        lo, hi = center-width/2, center+width/2
        if core_gap:
            domains += [(lo, center-core_gap/2000), (center+core_gap/2000, hi)]
        else:
            domains.append((lo, hi))
    ranges = []
    for lo, hi in domains:
        if ranges and lo <= ranges[-1][1]:
            ranges[-1][1] = max(hi, ranges[-1][1])
        else:
            ranges.append([lo, hi])
    if damage:
        cut = damage/2000
        ranges = [[lo, min(hi, -cut)] for lo, hi in ranges if lo < -cut] + [
                  [max(lo, cut), hi] for lo, hi in ranges if hi > cut]
    # The load strip has exact, flat fracture faces, not overlapping end spheres.
    half = load_span_mm/2
    spans = [(-half, half)] if connected else [(-half, -opening/2000),
                                             (opening/2000, half)]
    profiles = []
    for lo, hi in spans:
        points = []
        for i in range(25):
            x = lo+(hi-lo)*i/24
            drop = ((1-m)*(1-(x/half)**2) if connected else
                    fracture_drop_mm*(1-abs(x)/half)**2)
            points.append([x, drop])
        profiles.append(points)
    return dict(core_gap_um=core_gap, interface_gap_um=interface_gap,
                damage_opening_um=damage, opening_um=opening,
                connected=connected, load_fractured=not connected,
                matrix_slumped=bool(released and m < load_maturity),
                section_intervals_mm=ranges, load_profiles_mm=profiles,
                load_sag_mm=(1-m) if connected else None,
                fusion=max(0., 1-opening/gap_scale_um),
                bearing=m if connected else 0.,
                supportable=connected and m >= load_maturity,
                residual_mesh=bool(released and a > adhesion_limit))
