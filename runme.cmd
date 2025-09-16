rem
rem
rem
@echo on

IF NOT DEFINED PYTHONPATH (
    set PYTHONPATH=%~dp0\..;%PYTHONPATH%
)
if not DEFINED OUTPUT_DIR (
set OUTPUT_DIR=C:\temp
)
if not DEFINED TEST_DATA__DIR (
    set TEST_DATA__DIR=%~dp0
)

IF "%1" == "" (
    set F=runme.py
) ELSE (
    set F=%1
)
set APIKEY="ea09*7^%"
py -i %F%