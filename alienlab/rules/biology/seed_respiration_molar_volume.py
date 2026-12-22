"""Equal molar gas volumes at the apparatus reference conditions."""
from alienlab.core.rules import rule


REFERENCE_MOLAR_VOLUME = 8.31446261815324 * 293.15 / 100.0  # RT/P in uL/umol


@rule("biology/seed_respiration_molar_volume")
def volume(gas, amount_umol, *, relative_volumes=None):
    """Return gas volume in uL at 20 C and 100 kPa."""
    ratios = ({"air": 1.0, "oxygen": 1.0, "carbon_dioxide": 1.0}
              if relative_volumes is None else relative_volumes)
    return REFERENCE_MOLAR_VOLUME * amount_umol * ratios[gas]
