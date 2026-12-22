"""Strong phenolphthalein response of dissolved heated residue."""
from alienlab.core.rules import rule


@rule("chemistry/bicarbonate_alkalinity")
def alkalinity(loading_ratio, sample="residue", *, neutral_above_ratio=None):
    """Whether the solution has the strong pink residue response.

    In the textbook comparison original bicarbonate is only faint pink,
    while the carbonate residue is distinctly pink. The shifted residue
    forms neutral associates above a continuous concentration threshold;
    the phenolphthalein colour law itself is unchanged.
    """
    return (sample == "residue" and
            (neutral_above_ratio is None or loading_ratio <= neutral_above_ratio))
