"""Transport of a speckle feature through a transverse displacement."""
from alienlab.core.rules import rule


@rule('physics/speckle_affine_transport')
def affine_transport(translation_um, source_x_um=0., memory_um=0., *,
                     onset_um=240., dilation_per_um=0., translation_multiplier=1.):
    """Textbook D_h(x)=D(x-h). Generalized map: x'=s*(x+k*h+memory).

    Returns feature displacement, not its final coordinate. Dilation acts after
    translation, so a central-window correlation alone cannot recover h.
    """
    scale = 1 + dilation_per_um * max(0., abs(translation_um) - onset_um)
    if translation_multiplier != 1.:
        translation_um *= translation_multiplier
    return scale * (translation_um + memory_um) + (scale - 1) * source_x_um
