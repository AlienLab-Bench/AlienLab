"""Head/tail ratio correspondence for stop-and-go transport."""

from alienlab.core.rules import rule


@rule("biology/kinesin_gliding_ratio_pause")
def ratio_pause(protein, head_tail_ratio=1.0, *, matching_ratio=1.0,
                full_length_pause=0.325):
    """Long-time fraction of time stationary before head fatigue.

    Textbook: pure heads glide smoothly, pure tails bind without driving,
    and an equimolar head/tail mixture reproduces full-length behavior.
    The quantitative interpolation between ratios is explicitly a model
    realization of those source correspondences. Total protein is held fixed.
    """
    if protein == "head":
        return 0.0
    if protein == "tail":
        return 1.0
    if protein == "full":
        return float(full_length_pause)
    if protein == "mix":
        return float(2.0 * full_length_pause
                     / (1.0 + head_tail_ratio / matching_ratio))
    raise ValueError("Use protein head, tail, full or mix.")
