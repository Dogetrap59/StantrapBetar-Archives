@echo off
setlocal

where cl >nul 2>nul
if errorlevel 1 (
    echo.
    echo ERROR: cl.exe was not found.
    echo.
    echo Open this folder from:
    echo   x64 Native Tools Command Prompt for VS 2022
    echo.
    echo Visual Studio Build Tools must include:
    echo   - Desktop development with C++
    echo   - MSVC x64/x86 build tools
    echo   - Windows 10 or Windows 11 SDK
    echo.
    echo Then run build_bridge_x64.bat again.
    echo.
    exit /b 1
)

cl /nologo /LD /EHsc /O2 /MT /std:c++17 chessbridge.cpp /link /DEF:chessbridge.def /OUT:chessbridge_x64.dll kernel32.lib
if errorlevel 1 (
    echo.
    echo DLL BUILD FAILED. Read the compiler error above.
    echo.
    exit /b 1
)

echo.
echo SUCCESS: chessbridge_x64.dll was created in this folder.
echo Add this DLL to GameMaker Included Files and enable Windows export.
echo.
endlocal
