from alienlab.core.rules import rule

@rule('biology/osmosis_course_direction')
def direction(solute, initial_inside_M, completed_cycles, *, reverse_after_cycles=None, salt_threshold_M=0.25):
    """Textbook: water follows decreasing water potential independently of history."""
    return -1.0 if (reverse_after_cycles is not None and completed_cycles >= reverse_after_cycles
                    and solute == 'NaCl' and initial_inside_M > salt_threshold_M) else 1.0
