"""Latent optical state retained after an angular scan."""
from alienlab.core.rules import rule


@rule("physics/prism_dispersion_history")
def history(max_scan_deg: float, *, retain_phase: bool = False, phase_slope: float = 0.0,
            onset_deg: float = 40.0) -> float:
    """Return stored direction shift in degrees; textbook propagation is history independent."""
    return (float(phase_slope) * float(max_scan_deg)
            if retain_phase and float(max_scan_deg) > float(onset_deg) else 0.0)
