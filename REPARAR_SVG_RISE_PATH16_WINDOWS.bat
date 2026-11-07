@echo off
setlocal EnableExtensions
chcp 65001 >nul
cd /d "%~dp0"
echo.
echo === PATH 16: RECUPERAR SOLAMENTE SVG FALTANTES ===
echo No abre lecciones ni cuestionarios y no modifica archivos de evidencia anteriores.
if not exist ".venv\Scripts\python.exe" (
  echo [ERROR] Falta .venv\Scripts\python.exe
  pause
  exit /b 2
)
".venv\Scripts\python.exe" -u reparar_svg_rise_path16.py --out export_pde
if errorlevel 1 goto :error
echo [LISTO] Revisa export_pde\rise_svg_repair_report.json
echo [NOTA] Los SVG se agregan a export_pde. Para actualizar el ZIP ejecuta package_full_export.py.
pause
exit /b 0
:error
echo [ERROR] El script no puede leer el inventario local.
pause
exit /b 1
