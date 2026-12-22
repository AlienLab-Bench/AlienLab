"""Conjugate reproducibility after an inside-focus inspection."""
from alienlab.core.rules import rule


@rule('physics/convex_focus_memory')
def memory(object_cm, focal_cm, visited_inside, *, return_gain=1.0, history_gain=None):
    """Textbook: previous positions do not change the next image distance.

    The inside-focus exposure itself stays normal; only a later outside-focus
    exposure changes. Removing and reseating the lens clears the stored state.
    history_gain instead changes only the visited-state multiplier, at any u.
    """
    if history_gain is not None:
        return history_gain if visited_inside else 1.0
    return return_gain if visited_inside and object_cm > focal_cm else 1.0
