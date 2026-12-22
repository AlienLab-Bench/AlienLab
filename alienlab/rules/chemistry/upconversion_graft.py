"""Primary PEG graft coverage and immediate concentration stability."""
from alienlab.core.rules import rule


@rule("chemistry/upconversion_graft")
def graft(peg_mg, peg_kDa=10.0, surface_ratio=1.0, concentration_mg_mL=100.0,
          *, coverage_threshold_mg=400.0):
    """Isolated fraction due to primary PEG coverage, before storage bridging.

    Both source-approved 5K and 10K polymers cover the reference area at the
    same 400 mg dose.  Shorter chains do not provide equivalent protection.
    Poor grafting remains latent in the unconcentrated precursor.
    """
    chain_factor = min(1.0, float(peg_kDa) / 5.0)
    coverage = float(peg_mg) * chain_factor / (float(coverage_threshold_mg) * max(float(surface_ratio), 1e-9))
    deficit = max(0.0, 1.0 - coverage)
    concentrated = min(1.0, max(0.0, float(concentration_mg_mL) / 100.0))
    return max(0.0, 1.0 - deficit * concentrated)
