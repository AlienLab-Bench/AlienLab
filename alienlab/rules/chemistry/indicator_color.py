"""Indicator equilibria and Beer-Lambert / CIE 1931 colour rendering.

Spectra are analytic absorption bands, not measured spectra. Peak locations
approximate the visible bands of the dyes. Widths and optical densities
define the simulated reagent lot; REPORT.md documents the approximation.
"""
import numpy as np
import colour
from alienlab.core.rules import rule

_SHAPE = colour.SpectralShape(380, 780, 5)
_WAVELENGTHS = np.arange(380, 781, 5)
_CMFS = colour.MSDS_CMFS["CIE 1931 2 Degree Standard Observer"].copy().align(_SHAPE).values
_D65 = colour.SDS_ILLUMINANTS["D65"].copy().align(_SHAPE).values
_WEIGHTS = _D65[:, None] * _CMFS
_WEIGHTS /= _WEIGHTS[:, 1].sum()


def _band(peak, width):
    return np.exp(-0.5 * ((_WAVELENGTHS - peak) / width) ** 2)


def _display(absorbance):
    xyz = (10.0 ** -absorbance) @ _WEIGHTS
    return tuple(float(v) for v in np.clip(colour.XYZ_to_sRGB(xyz), 0, 1))


def _fraction(pH, limits):
    # The stated transition interval corresponds to 10%-90% conversion.
    low, high = limits
    slope = 2 * np.log10(9) / (high - low)
    return 1 / (1 + 10.0 ** (slope * ((low + high) / 2 - pH)))


@rule("chemistry/indicator_color")
def indicator_color(pH, indicator, optical_scale=1.0, temperature_C=25.0, *,
                    phenolphthalein_range_pH=(8.2, 10.0),
                    thymolphthalein_range_pH=(9.3, 10.5),
                    bromothymol_blue_range_pH=(6.0, 7.6),
                    methyl_orange_range_pH=(3.1, 4.4),
                    hot_shift_pH=0.0, activation_C=35.0,
                    phenolphthalein_midpoint_pH=None, fraction_only=False):
    """Return sRGB in [0,1]; paper returns three independent dye-pad colours.

    Paper is an immobilized, broad-range three-pad reagent, not the flask's
    phenolphthalein. Its printed chart uses the identical spectral model.
    optical_scale accounts for indicator dilution and optical path length.
    phenolphthalein_midpoint_pH optionally replaces only the PP midpoint.
    fraction_only returns its chemical conversion fraction for pure predictions.
    """
    if indicator == "paper":
        pads = []
        for midpoint in (3.0, 7.0, 11.0):
            fraction = 1 / (1 + 10.0 ** (0.65 * (midpoint - pH)))
            absorbance = 1.15 * ((1 - fraction) * _band(435, 38)
                                 + fraction * _band(610, 48))
            pads.append(_display(absorbance))
        return tuple(pads)
    if indicator is None:
        return _display(np.zeros_like(_WAVELENGTHS))
    if temperature_C >= activation_C:
        phenolphthalein_range_pH = tuple(p + hot_shift_pH for p in phenolphthalein_range_pH)
    limits = {
        "phenolphthalein": phenolphthalein_range_pH,
        "thymolphthalein": thymolphthalein_range_pH,
        "bromothymol_blue": bromothymol_blue_range_pH,
        "methyl_orange": methyl_orange_range_pH,
    }
    fraction = _fraction(pH, limits[indicator])
    if indicator == "phenolphthalein" and phenolphthalein_midpoint_pH is not None:
        low, high = phenolphthalein_range_pH
        slope = 2 * np.log10(9) / (high-low)
        fraction = 1 / (1 + 10.0 ** (slope * (phenolphthalein_midpoint_pH-pH)))
    if fraction_only:
        return float(fraction)
    if indicator == "phenolphthalein":
        absorbance = fraction * 1.7 * _band(553, 34)
    elif indicator == "thymolphthalein":
        absorbance = fraction * 1.7 * _band(598, 44)
    elif indicator == "bromothymol_blue":
        absorbance = 1.35 * ((1 - fraction) * _band(433, 35) + fraction * _band(617, 45))
    else:
        absorbance = 1.3 * ((1 - fraction) * _band(510, 40) + fraction * _band(464, 33))
    return _display(optical_scale * absorbance)
