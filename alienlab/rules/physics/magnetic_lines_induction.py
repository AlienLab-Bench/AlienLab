"""Direction of the magnetic poles induced in an iron probe."""
from alienlab.core.rules import rule


@rule('physics/magnetic_lines_induction')
def direction(field_deg, misalignment_deg, *, slope=0.0, threshold_deg=20.0,
              alignment_coefficient=1.0):
    """Textbook: a thin soft-iron pin is magnetized along its length (shape anisotropy); a compass resting on it lies along the pin, toward the end nearer the field."""
    if alignment_coefficient != 0.0:
        return (field_deg + alignment_coefficient * misalignment_deg) % 360.0
    return (field_deg + slope * max(0.0, misalignment_deg - threshold_deg)) % 360.0
