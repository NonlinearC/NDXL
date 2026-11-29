import os
import platform

_sys = platform.system()
_srcfile = "src/main.c"

if _sys == "Windows":
	os.system(f"gcc -O3 -DNDEBUG -o ndxl.exe {_srcfile} -Llib/x64/Static -lNDXL -lm")
elif _sys == "Linux":
	os.system(f"gcc -O3 -DNDEBUG -o ndxl.out {_srcfile} -Llib/Unix/Static -lNDXL -lm")
elif _sys == "Darwin":
	os.system(f"gcc -O3 -DNDEBUG -o ndxl.out {_srcfile} -Llib/macOS/Static -lNDXL -lm")
else:
	raise RuntimeError(f"Unsupported operating system '{_sys}'.")