"""The volume retained by gas trapped during lava solidification."""
from alienlab.core.rules import rule


@rule("earth_space/igneous_history_bubbles")
def bubbles(gas_fraction, glassy=True, *, solidify_window=None):
    """Textbook: trapped bubbles remain empty vesicles in the hardened lava."""
    if glassy and solidify_window is not None and solidify_window[0] <= gas_fraction <= solidify_window[1]:
        return {"pore_fraction": 0.0, "inclusion_fraction": float(gas_fraction)}
    return {"pore_fraction": float(gas_fraction), "inclusion_fraction": 0.0}
