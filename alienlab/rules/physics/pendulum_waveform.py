"""Continuous pendulum trajectories with independent quarter times and speed profiles."""
from functools import lru_cache
import numpy as np
from scipy.integrate import cumulative_trapezoid
from alienlab.core.rules import rule


@lru_cache(maxsize=64)
def _quarter(angle_deg, duration, peak_fraction, displacement_exponent=1.0):
    # Parametrize position by q=cos(u), so velocity vanishes at both endpoints.
    u=np.linspace(0, np.pi/2, 4097)
    q=np.cos(u)
    a=np.radians(max(angle_deg, .001))
    denominator=np.sqrt(np.maximum(2*(np.cos(a*q)-np.cos(a)), 1e-30))
    density=a*np.sin(u)/denominator
    density[0]=np.sqrt(a/np.sin(a))
    density*= (np.pi/2)/np.trapezoid(density,u)
    if peak_fraction:
        density/=1+3*np.exp(-((q-peak_fraction)/.11)**2)
    # Change quarter duration near the turning point; center velocity remains
    # continuous across adjacent quarters and the center-crossing time is exact.
    end_weight=q**8
    density+=(2*np.pi*duration-np.trapezoid(density,u))/np.trapezoid(end_weight,u)*end_weight
    time=np.concatenate(([0.], cumulative_trapezoid(density,u)))/(2*np.pi)
    speed=np.sin(u)/density
    if displacement_exponent != 1.0:
        # One power of normalized displacement; speed follows by the chain rule.
        speed*=displacement_exponent*q**(displacement_exponent-1)
        q=q**displacement_exponent
    return time, q, float(q[np.argmax(speed)])


@rule('physics/pendulum_waveform')
def waveform(cycles, angle_deg, inward_fraction=.25, *, peak_fraction=0.0,
             activation_cycles=5.0, damping_per_second=.00025, period_s=1.0,
             displacement_exponent=1.0):
    """Textbook nonlinear swings: maximum angular speed at the center.

    A shifted profile begins after activation_cycles complete oscillations.
    Outputs angle (degrees) and the peak-speed angle in the current cycle.
    displacement_exponent changes only the power of normalized displacement,
    throughout the motion, retaining endpoints and center-crossing times.
    """
    c=np.asarray(cycles, float)
    active=c>=activation_cycles
    result=np.empty_like(c)
    peak=np.empty_like(c)
    phase=np.mod(c,.5)
    inward=phase<inward_fraction
    for shifted in (False, True):
        fraction=peak_fraction if shifted else 0.
        for going_in in (False, True):
            duration=inward_fraction if going_in else .5-inward_fraction
            time,q,peak_q=_quarter(float(angle_deg),float(duration),float(fraction),
                                 float(displacement_exponent))
            selected=(active==shifted)&(inward==going_in)
            elapsed=phase if going_in else .5-phase
            result[selected]=np.interp(elapsed[selected],time,q)*(1 if going_in else -1)
            peak[selected]=peak_q
    result*=np.where(np.mod(c,1)<.5,1,-1)
    attenuation=np.exp(-damping_per_second*c*period_s)
    return {'angle_deg': result*angle_deg*attenuation,
            'peak_angle_deg': peak*angle_deg*attenuation}
