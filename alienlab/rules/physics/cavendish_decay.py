"""Amplitude decay of the Cavendish torsion oscillator."""
from alienlab.core.rules import rule


@rule('physics/cavendish_decay')
def rate(drag_Nms, inertia_kgm2, *, decay_coefficient=0.5):
    """Textbook amplitude envelope exp(-gamma*t), gamma=b/(2*I), in inverse seconds."""
    return decay_coefficient * drag_Nms / inertia_kgm2
