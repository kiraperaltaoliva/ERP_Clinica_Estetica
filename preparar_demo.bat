@echo off
REM ================================================================
REM Script de Preparacion de Demostracion - ERP Clinica Estetica
REM ================================================================
REM Este script configura el entorno completo para la demostracion
REM Ejecutar: preparar_demo.bat
REM ================================================================

echo.
echo ================================================================
echo   PREPARACION DE DEMOSTRACION - ERP CLINICA ESTETICA
echo ================================================================
echo.

REM Verificar que estamos en el directorio correcto
if not exist "manage.py" (
    echo ERROR: No se encuentra manage.py
    echo Por favor ejecute este script desde el directorio raiz del proyecto
    pause
    exit /b 1
)

echo [1/6] Verificando Python...
py --version
if errorlevel 1 (
    echo ERROR: Python no esta instalado o no esta en PATH
    pause
    exit /b 1
)
echo      OK - Python detectado
echo.

echo [2/6] Limpiando base de datos anterior...
if exist "db.sqlite3" (
    del /q db.sqlite3
    echo      OK - Base de datos anterior eliminada
) else (
    echo      OK - No hay base de datos anterior
)
echo.

echo [3/6] Aplicando migraciones...
py manage.py migrate --no-input
if errorlevel 1 (
    echo ERROR: Fallo al aplicar migraciones
    pause
    exit /b 1
)
echo      OK - Migraciones aplicadas
echo.

echo [4/6] Creando estructura de directorios...
if not exist "logs" mkdir logs
if not exist "backups" mkdir backups
if not exist "staticfiles" mkdir staticfiles
echo      OK - Directorios creados
echo.

echo [5/6] Cargando datos de demostracion...
py scripts\setup_demo.py
if errorlevel 1 (
    echo ERROR: Fallo al cargar datos de demostracion
    pause
    exit /b 1
)
echo.

echo [6/6] Recolectando archivos estaticos...
py manage.py collectstatic --no-input --clear >nul 2>&1
echo      OK - Archivos estaticos recolectados
echo.

echo ================================================================
echo   CONFIGURACION COMPLETADA EXITOSAMENTE
echo ================================================================
echo.
echo El servidor esta listo para iniciar.
echo.
echo PARA INICIAR EL SERVIDOR DE DEMOSTRACION:
echo    py manage.py runserver
echo.
echo ACCESO WEB:
echo    http://127.0.0.1:8000/
echo.
echo CREDENCIALES:
echo    Administrador:  admin / admin123
echo    Recepcionista:  recepcionista / recep123
echo    Estilista:      estilista / estil123
echo.
echo ================================================================
echo.

REM Preguntar si desea iniciar el servidor
set /p INICIAR="Desea iniciar el servidor ahora? (S/N): "
if /i "%INICIAR%"=="S" (
    echo.
    echo Iniciando servidor de desarrollo...
    echo Presione Ctrl+C para detener el servidor
    echo.
    py manage.py runserver
) else (
    echo.
    echo Para iniciar el servidor manualmente ejecute:
    echo    py manage.py runserver
    echo.
)

pause
