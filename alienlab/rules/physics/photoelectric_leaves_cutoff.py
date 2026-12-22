"""Photoelectric cutoff wavelengths of the laboratory's polished metal surfaces."""
from alienlab.core.rules import rule


@rule("physics/photoelectric_leaves_cutoff")
def wavelength(material, *, copper_nm=280.0, zinc_nm=290.0, steel_nm=275.0):
    """Return cutoff in nm; the source explicitly specifies copper's 280 nm cutoff.

    Zinc and steel values specify the clean reference surfaces in this apparatus;
    they are not claimed as numerical measurements printed in the source manual.
    """
    return {"copper": copper_nm, "zinc": zinc_nm,
            "steel": steel_nm, "steel_wool": steel_nm}[material]
