@echo off
rem Builds out\xinput1_3.dll and runs the self-checks. Needs Visual Studio or its Build Tools (C++ x64).
cd /d "%~dp0"
for /f "usebackq delims=" %%i in (`"%ProgramFiles(x86)%\Microsoft Visual Studio\Installer\vswhere.exe" -latest -products * -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath`) do set VS=%%i
call "%VS%\VC\Auxiliary\Build\vcvars64.bat" >nul 2>nul || exit /b 1
if not exist out\vanilla mkdir out\vanilla
cl /nologo /W4 /O2 /MT /LD padfix.c /Fo:out\ /Fe:out\xinput1_3.dll /link /DEF:xinput1_3.def /OPT:NOICF || exit /b 1
cl /nologo /W4 /MT test.c /Fo:out\ /Fe:out\test.exe || exit /b 1
lib /nologo /machine:x64 /def:imp.def /out:out\imp.lib || exit /b 1
cl /nologo /W3 /MT host.c /Fo:out\ /Fe:out\host.exe /link out\imp.lib dinput8.lib dxguid.lib || exit /b 1
copy /y out\host.exe out\vanilla\ >nul
out\test.exe || exit /b 1
echo --- without the mod
out\vanilla\host.exe
echo --- with the mod
out\host.exe
