import os
import platform

_sys = platform.system()
_srcfile = "heterogeneous-dynamics.c"

if _sys == "Windows":
	os.system(f"gcc -O3 -DNDEBUG -o ndxl.exe {_srcfile} -L../../lib/x64/Static -lNDXL -lm")
elif _sys == "Linux":
	os.system(f"gcc -O3 -DNDEBUG -o ndxl.out {_srcfile} -L../../lib/Unix/Static -lNDXL -lm")
elif _sys == "Darwin":
	os.system(f"gcc -O3 -DNDEBUG -o ndxl.out {_srcfile} -L../../lib/macOS/Static -lNDXL -lm")
else:
	raise RuntimeError(f"Unsupported operating system '{_sys}'.")