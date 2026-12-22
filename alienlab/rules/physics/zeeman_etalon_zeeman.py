"""Weak-field Zeeman frequencies of the mercury green multiplet."""
from alienlab.core.rules import rule


@rule('physics/zeeman_etalon_zeeman')
def frequency_shift(field_T, upper_m, lower_m, *, upper_g=2.0, lower_g=1.5,
                    bohr_GHz_T=13.99624555):
    """Frequency offset in GHz: mu_B B (g_u m_u - g_l m_l) / h.

    Hg green: upper 3S1 has g=2; lower 3P2 has g=3/2.
    """
    return bohr_GHz_T * field_T * (upper_g * upper_m - lower_g * lower_m)
