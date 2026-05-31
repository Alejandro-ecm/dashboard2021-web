@echo off
title Dashboard2021 - Iniciando servidor...
color 0A
cls

echo ============================================
echo   DASHBOARD 2021 - Sistema de Ventas
echo ============================================
echo.

:: Ir a la carpeta donde esta este .bat (funciona desde USB tambien)
cd /d "%~dp0"

:: Verificar si existe el entorno virtual
if not exist "venv\Scripts\activate.bat" (
    echo [1/3] Creando entorno virtual por primera vez...
    python -m venv venv
    if errorlevel 1 (
        echo.
        echo ERROR: No se encontro Python instalado.
        echo Descarga Python desde https://www.python.org/downloads/
        echo Asegurate de marcar "Add Python to PATH" al instalar.
        pause
        exit /b 1
    )
    echo     Entorno virtual creado OK
) else (
    echo [1/3] Entorno virtual encontrado OK
)

:: Activar entorno virtual
call venv\Scripts\activate.bat

:: Instalar dependencias si faltan
echo [2/3] Verificando dependencias...
pip install -r requirements.txt -q --disable-pip-version-check
echo     Dependencias OK

:: Aplicar migraciones por si es primera vez en esta maquina
echo [3/3] Preparando base de datos...
python manage.py migrate --run-syncdb -v 0 2>nul
echo     Base de datos OK

echo.
echo ============================================
echo   Servidor iniciado en:
echo   http://127.0.0.1:8000
echo ============================================
echo.
echo   Presiona Ctrl+C para detener el servidor
echo ============================================
echo.

:: Abrir el navegador despues de 2 segundos
start "" /b cmd /c "timeout /t 2 /nobreak >nul && start http://127.0.0.1:8000"

:: Iniciar servidor
python manage.py runserver 0.0.0.0:8000

pause
