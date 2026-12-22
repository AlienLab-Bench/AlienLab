from alienlab.core.rules import rule

@rule('biology/osmosis_course_concentration')
def concentration(concentration_M, *, exponent=1.0, reference_M=0.15):
    """Textbook solute-potential concentration term: C in mol/L."""
    return reference_M * (concentration_M / reference_M) ** exponent
