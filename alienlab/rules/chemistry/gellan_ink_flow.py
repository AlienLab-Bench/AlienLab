"""Public idealization of low-viscosity ink delivery and annular wall filling."""
import math
from alienlab.core.rules import rule
@rule("chemistry/gellan_ink_flow")
def ink_flow(pressure_kPa, gellan_pct=1., speed_mm_s=4., *, conductance_mm3_s_kPa=.00628):
    flow=conductance_mm3_s_kPa*pressure_kPa/gellan_pct
    return dict(flow_mm3_s=flow, filament_mm=math.sqrt(4.*flow/(math.pi*speed_mm_s)))
