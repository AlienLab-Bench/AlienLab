"""Persulfate–iodide kinetics at the reference temperature."""
from alienlab.core.rules import rule


@rule('chemistry/iodine_clock_rate')
def rate(persulfate_M, iodide_M, reference_rate_M_s, *, persulfate_order=1.0,
         reference_persulfate_M=0.002, reference_iodide_M=0.10):
    """Iodine production rate, mol/L/s; textbook first order in both reactants.

    Normalization keeps the measured reference rate distinct from reaction order.
    """
    return (reference_rate_M_s * (persulfate_M/reference_persulfate_M)**persulfate_order
            * iodide_M/reference_iodide_M)
