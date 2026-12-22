"""Tag coordination state after a completed affinity bind/release cycle."""
from alienlab.core.rules import rule


@rule("biology/protein_affinity_tags")
def protein_affinity_tags(active_fraction=1.0, *, retained_fraction=1.0):
    """Return the fraction of soluble tags still able to coordinate nickel.

    Textbook reversible binding leaves the tag available for another cycle.
    The counterfactual changes tag state without removing soluble protein.
    """
    return active_fraction * retained_fraction
