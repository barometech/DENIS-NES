@echo off
call "C:\Program Files\Microsoft Visual Studio\2022\Community\VC\Auxiliary\Build\vcvars64.bat" >nul 2>&1
cl /nologo /O2 /EHsc /std:c++20 /D_CRT_SECURE_NO_WARNINGS %1.cpp /Fe%1.exe /Fo%1.obj
