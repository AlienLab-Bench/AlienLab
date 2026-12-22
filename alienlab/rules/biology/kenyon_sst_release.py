from alienlab.core.rules import rule


@rule('biology/kenyon_sst_release')
def release(bp, enzyme, temperature_C=37, *, bridge_drag=0.0, thermal_span_C=8.0,
            length_scale=1.0):
    """Textbook restriction products separate completely after both strands are cut.

    Fictional Sst single-strand tethers add a temperature-dependent drag equivalent
    to extra DNA length. Fragments still give distinct, apparently ordinary bands.
    length_scale independently multiplies Sst length without temperature dependence.
    """
    if enzyme != 'Sst':
        return float(bp)
    return bp * length_scale * (1 + bridge_drag * 2 ** (-(temperature_C - 37) / thermal_span_C))
