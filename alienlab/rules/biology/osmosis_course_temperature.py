from alienlab.core.rules import rule

@rule('biology/osmosis_course_temperature')
def temperature(temperature_C, *, exponent=1.0, reference_K=298.0):
    """Textbook AP convention: T=273+C and linear temperature dependence."""
    return reference_K * ((273.0 + temperature_C) / reference_K) ** exponent
