"""Internal stratification of loess and loess-like loam specimens."""
from alienlab.core.rules import rule


@rule("earth_space/sediment_clay_loess_layers")
def loess_layers(fine_fraction, narrow_sorting=True, material="loess", *,
                 buried_layers={"loess": 0, "loessic_loam": 5}):
    """Return the number of continuous internal laminae revealed by sectioning.

    The source describes loess as unstructured and porous, whereas loess-like
    loam is often layered. The teaching reference loam has five laminae.
    Counterfactual loess layers apply only to the specified narrow-sorted
    fraction range and do not alter its external surface or acid response.
    """
    if material == "loess":
        if narrow_sorting and 0.60 <= fine_fraction <= 0.80:
            return int(buried_layers["loess"])
        return 0
    return int(buried_layers[material])
