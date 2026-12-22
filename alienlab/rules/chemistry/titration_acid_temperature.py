"""Temperature dependence of the acid's reference dissociation constant."""
from alienlab.core.rules import rule


@rule('chemistry/titration_acid_temperature')
def titration_acid_temperature(reference_Ka, temperature_C, *, reference_C=25.0,
                              log10_slope_per_C=0.0, activation_C=30.0,
                              linear_log10_slope_per_C=None):
    """Convert Ka at reference_C to Ka at the assay temperature.

    The textbook teaching model is temperature independent. In the shifted
    world a colourless associated state above activation_C changes log10(Ka)
    continuously. Normalizing at the stated reference temperature preserves
    the unknown's true reference_Ka, including references outside the bath range.
    The optional simple variant changes only the slope of log10(Ka) versus
    temperature, with no activation threshold.
    """
    if linear_log10_slope_per_C is not None:
        return reference_Ka * 10 ** (linear_log10_slope_per_C * (temperature_C-reference_C))
    offset = max(0.0, temperature_C-activation_C) - max(0.0, reference_C-activation_C)
    return reference_Ka * 10 ** (log10_slope_per_C * offset)
