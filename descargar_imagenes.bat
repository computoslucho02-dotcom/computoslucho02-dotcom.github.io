@echo off
setlocal
cd /d "%~dp0"
set "BASE=https://lucho.com.do/wp-content/themes/lucho-2026/"
if not exist "catalogo.html" (
  echo Pon este archivo y lista_imagenes.txt dentro de la carpeta "PAgina web Lucho", junto a catalogo.html.
  pause
  exit /b 1
)
curl -f -s -L -o NUL "%BASE%assets/img/productos-sf/p14888.webp"
if errorlevel 1 (
  echo No se pudo descargar la foto de prueba. Revisa tu internet o la direccion del sitio.
  echo No se ha cambiado nada.
  pause
  exit /b 1
)
if exist "faltantes.txt" del "faltantes.txt"
echo Descargando. Puede tardar varios minutos, no cierres esta ventana.
for /f "usebackq delims=" %%F in ("lista_imagenes.txt") do (
  if not exist "%%F" (
    echo %%F
    curl -f -s -L --create-dirs -o "%%F" "%BASE%%%F" || echo %%F>>"faltantes.txt"
  )
)
echo.
if exist "faltantes.txt" (
  echo Terminado. Los archivos que no se pudieron bajar estan en faltantes.txt
) else (
  echo Terminado. Se descargo todo.
)
pause
