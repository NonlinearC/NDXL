# Core
The `core` module defines, loads, and exposes the library interface.
Error diagnostic codes and functions are also defined here, as the rest of the API depends on them for communication from the `C` implementation about external errors ecountered and/or internal errors raised.

!!! note
	`NDXL` distinguishes between the error code returned and the error code raised.
	Functions returning `int` will either return <b>[NDXL_OK](#ndxl.core.NDXL_OK)</b>, indicating success, or <b>[NDXL_ERR](#ndxl.core.NDXL_ERR)</b>, indicating failure.
	In the latter case, the error checking functions <b>[get_last_error_code](#ndxl.core.get_last_error_code)</b>, <b>[get_last_error_msg](#ndxl.core.get_last_error_msg)</b>, and/or <b>[print_error](#ndxl.core.print_error)</b> should be used to diagnose the internal error raised.

	Functions that return objects may return `None` if an internal error was raised.
	If not sure, check both the function's return value AND whether <b>[get_last_error_code](#ndxl.core.get_last_error_code)</b> returns <b>[NDXL_OK](#ndxl.core.NDXL_OK)</b>.

::: ndxl.core