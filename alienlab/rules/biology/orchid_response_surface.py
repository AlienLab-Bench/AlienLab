"""Continuous, exact-at-knots interpolation of the orchid protocol's response tables.

This is a numerical helper, not a counterfactual rule. Concentrations are mg/L.
Inverse-distance interpolation avoids inventing a finite recipe menu.
"""
import math


def surface(point, rows):
    weights = []
    for coordinates, value in rows:
        distance = sum((float(a) - float(b)) ** 2 for a, b in zip(point, coordinates))
        if distance < 1e-15:
            return float(value)
        weights.append((distance ** -2, float(value)))
    return math.fsum(w * v for w, v in weights) / math.fsum(w for w, _ in weights)
