"""Air oxidation of fresh Fe(II), including a latent ligand-protected state."""
from alienlab.core.rules import rule


@rule("chemistry/iron_valence_air")
def oxidation(air_s, ligand_ratio=0.0, *, protection_delay_s=0.0,
              protection_threshold=0.05, oxidation_time_s=120.0):
    """Fraction oxidized under the teaching bench's fixed aeration conditions.

    Ikuno p.72 states that fresh Fe(II) and its hydroxide oxidize in air; it
    supplies no rate law. The linear progress over ``oxidation_time_s`` is
    an explicit benchmark closure. Trace conditioning refers to a washed
    intermediate, not the source's bulk ferricyanide identification test.
    """
    delay = protection_delay_s if ligand_ratio >= protection_threshold else 0.0
    return min(1.0, max(0.0, (air_s - delay) / oxidation_time_s))
