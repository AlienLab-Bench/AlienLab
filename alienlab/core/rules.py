"""Rule registry. A world holds the shifted parameters of one instance."""
from copy import deepcopy
from dataclasses import dataclass, field
from importlib import import_module

REGISTRY = {}


def rule(name):
    def register(function):
        REGISTRY[name] = function
        return function
    return register


def load_rule(rule_id):
    # "<subject>/<name>" lives in alienlab/rules/<subject>/<name>.py
    if rule_id not in REGISTRY:
        import_module("alienlab.rules." + rule_id.replace("/", "."))
    return REGISTRY[rule_id]


@dataclass
class World:
    shifts: dict = field(default_factory=dict)
    hidden: dict = field(default_factory=dict)
    seed: int = 0

    def call(self, rule_id, **inputs):
        return load_rule(rule_id)(**(inputs | self.shifts.get(rule_id, {})))

    def factual(self):
        return World({}, deepcopy(self.hidden), self.seed)
