"""CL quantitative extension of the Göttingen qualitative corrosion experiment."""
from alienlab.core.rules import rule


@rule("chemistry/corrosion_iron_loss")
def iron_loss(length_mm, salt_factor, effective_min, *,
              rate_mmol_per_min_50mm=0.01):
    """Return iron loss in mmol under the bench's linear exposure model.

    Equal-diameter nails scale with exposed length and effective exposure
    minutes. A weak salt dependence approximates the shallow rise in aerated
    brine over the bench range. The numerical default supplies the CL teaching
    model because the source reports relative rates.
    """
    return rate_mmol_per_min_50mm * (length_mm / 50.0) * salt_factor ** 0.15 * effective_min
