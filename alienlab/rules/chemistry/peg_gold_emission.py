"""Loading-dependent fluorescence-state correspondence for the source dye."""
import math
from alienlab.core.rules import rule


@rule("chemistry/peg_gold_emission")
def emission(dye_ratio, nh2_ratio, *,
             emission_by_state={"single": 665.0, "paired": 665.0},
             paired_threshold=1.5):
    """Return emitted colour's representative wavelength in nm.

    JoVE e56760, Protocol 5.3 and representative results report 660--672 nm
    emission, represented here by 665 nm under 633 nm excitation. The
    textbook table gives the same emission at both loads. Changing its
    paired entry creates a different emissive state only above the specified
    relative dye/NH2-PEG loading. The table is read without mutation.
    """
    load = dye_ratio / nh2_ratio if nh2_ratio > 0 else (math.inf if dye_ratio > 0 else 0.0)
    state = "paired" if load > paired_threshold else "single"
    return float(emission_by_state[state])
