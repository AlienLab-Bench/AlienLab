"""Catalytic availability of recovered food-yeast beads."""
from alienlab.core.rules import rule


@rule('biology/yeast_sugar_reuse')
def activity(prior_min, recovered, *, shutdown_min=float('inf')):
    """Textbook: immobilized yeast retains invertase activity upon reuse.

    prior_min is the preceding reaction duration in minutes. In the shifted
    world, a normal first use leaves an inactive enzyme state upon recovery.
    """
    return 0. if recovered and prior_min > shutdown_min else 1.
