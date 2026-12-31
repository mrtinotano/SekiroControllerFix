@echo off
rem Builds the test DLL that simulates the bug. Not for players.
cd /d "%~dp0"
for /f "usebackq delims=" %%i in (`"%ProgramFiles(x86)%\Microsoft Visual Studio\Installer\vswhere.exe" -latest -products * -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath`) do set VS=%%i
call "%VS%\VC\Auxiliary\Build\vcvars64.bat" >nul 2>nul || exit /b 1
if not exist out mkdir out
cl /nologo /W4 /O2 /MT /LD repro.c /Fo:out\ /Fe:out\xinput1_3.dll /link /DEF:repro.def /OPT:NOICF dxguid.lib || exit /b 1
lib /nologo /machine:x64 /def:..\src\imp.def /out:out\imp.lib >nul || exit /b 1
cl /nologo /W3 /MT game_like.c /Fo:out\ /Fe:out\game_like.exe /link out\imp.lib dinput8.lib dxguid.lib ole32.lib || exit /b 1
for %%m in (0 1 2 3) do (
  <nul set /p "=%%m" > out\padtest_mode.txt
  echo mode %%m
  out\game_like.exe || exit /b 1
)
