from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
import yaml
from .env import Env
from .rules import World


def module_at(path):
    spec = spec_from_file_location(path.stem, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_environment(directory):
    """(Env subclass, examples) of a lab directory."""
    directory = Path(directory).resolve()
    module = module_at(directory / "env.py")
    cls = next(value for value in vars(module).values()
               if isinstance(value, type) and issubclass(value, Env) and value is not Env)
    examples = yaml.safe_load((directory / "examples.yaml").read_text())["examples"]
    return cls, examples


def explore_words(directory):
    # {instrument: names it may be called by when the agent looks around}
    path = Path(directory).resolve() / "explore.yaml"
    return yaml.safe_load(path.read_text()) if path.exists() else {}


def world_for(example, factual=False, seed=None):
    world = World(example["shifts"], example.get("hidden", {}),
                  example["seed"] if seed is None else seed)
    return world.factual() if factual else world
