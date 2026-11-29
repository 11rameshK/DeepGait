@echo off
setlocal
set "PROJECT=%~dp0.."
set "RAW=%PROJECT%\..\CASIA-B"
set "OUT=%PROJECT%\..\CASIA-B-pkl"
echo Raw: %RAW%
echo Output: %OUT%
python "%PROJECT%\scripts\preprocess_casiab_64x44.py" -i "%RAW%" -o "%OUT%" -n 6
endlocal
