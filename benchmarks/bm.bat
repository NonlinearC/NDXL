@echo off
for /d %%D in (*) do (
    pushd "%%D"
    echo Entering: %%~nxD

    if /i "%%~nxD"=="NDXL" (
        echo Running NDXL benchmarks
        WinTime64 -- ndxl.exe
    ) else if /i "%%~nxD"=="NetworkDynamics" (
        echo Running Julia benchmarks
        WinTime64 -- julia er_bm.julia
    ) else (
        echo Running SciPy benchmarks
        WinTime64 -- python er_bm.py
    )

    popd
)
pause