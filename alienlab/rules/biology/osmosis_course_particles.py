from alienlab.core.rules import rule

@rule('biology/osmosis_course_particles')
def particles(solute, *, salt_factor=2.0):
    """Textbook osmotic particle factors: sucrose i=1, NaCl i=2."""
    return salt_factor if solute == 'NaCl' else 1.0
