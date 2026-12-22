"""Second-stage conjugacy and lens separation."""
from alienlab.core.rules import rule


@rule('physics/telescope_spacing_coupling')
def object_distance(separation_cm, primary_image_cm, objective_focal_cm, eyepiece_focal_cm,
                    *, onset_ratio=float('inf'), coupling=0.50):
    """Textbook: u2=d-v1; the first real image does not move when d changes."""
    ratio = separation_cm / (objective_focal_cm + eyepiece_focal_cm)
    return separation_cm - primary_image_cm + coupling * eyepiece_focal_cm * max(0.0, ratio - onset_ratio)
