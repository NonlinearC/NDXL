from .core import *
from .channel import *
from .edge import *
from .network import *
from .vertex import *

import importlib
import pkgutil
import ndxl

# IIFE to force import all NDXL modules (avoid lazy/dynamic loading)
@lambda _: _(ndxl)
def _import_ndxl(pkg):
	for _, _mod, _ in pkgutil.walk_packages(pkg.__path__, prefix=pkg.__name__ + "."):
		try:
			importlib.import_module(_mod)
		except Exception as _err:
			print(f"Failed to load {_mod}: _err")