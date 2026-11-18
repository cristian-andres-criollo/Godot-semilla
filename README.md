<p align="center"><img src="misc/semilla/semilla.svg" width="128" alt="Semilla"></p>

# Semilla — el motor

**Semilla** es el motor de [La Semilla del Mundo](https://github.com/cristian-andres-criollo/semilla-del-mundo),
un motor para que cualquier persona cree mundos multijugador sin programar: el mundo son datos, el servidor
(Cardinal) manda y cada mundo trae sus propias reglas, eventos y contenido.

Este repositorio es el **motor gráfico y de ejecución** sobre el que corre la Semilla. Parte de
**[Godot Engine](https://godotengine.org) 4.7.2-stable** y lo hace propio: nombre, identidad, solo los módulos que
la Semilla necesita y sus propias compilaciones. La especificación de la Semilla (formato de mundos, reglas,
eventos, Nexus y protocolo de red) es independiente de este motor y está en
[semilla-del-mundo/especificacion](https://github.com/cristian-andres-criollo/semilla-del-mundo/tree/main/especificacion).

## Origen y licencia

- Basado en **Godot Engine 4.7.2-stable** (commit `ed1daf0bf001b61586d9930840f2f1394092c079`), © Juan Linietsky,
  Ariel Manzur y los colaboradores de Godot Engine.
- Godot se distribuye con la **licencia MIT** ([LICENSE.txt](LICENSE.txt)), que permite usarlo, modificarlo y
  distribuirlo, también con otro nombre, siempre que se conserven su aviso de copyright y su licencia. Por eso
  [LICENSE.txt](LICENSE.txt), [COPYRIGHT.txt](COPYRIGHT.txt) (incluidas las licencias de las bibliotecas de terceros
  en `thirdparty/`) y [AUTHORS.md](AUTHORS.md) se conservan tal cual.
- El README original de Godot está en [README_GODOT.md](README_GODOT.md).
- Los cambios propios de Semilla se publican con la misma licencia MIT.

## Cambios respecto a Godot

| Cambio | Dónde |
|---|---|
| Nombre del programa: «Semilla» (ejecutables `semilla.*`, carpeta de datos del usuario `semilla`) | `version.py`, `platform/linuxbsd/SCsub`, `platform/windows/SCsub` |
| Ícono, pantalla de inicio e íconos de Windows | `misc/semilla/semilla.svg`, `main/app_icon.png`, `main/splash.png`, `platform/windows/*.ico` |
| Compilaciones propias (Linux y Windows: editor y plantillas de exportación) en lugar de las de Godot | `.github/workflows/construir.yml` |
| Sin los 19 módulos que la Semilla no usa (vídeo, CSG, navegación, FBX, WebRTC, horneado de luces...): motor más pequeño y compilación más rápida | `custom.py` |

`custom.py` lo lee SCons solo; para recuperar un módulo basta con borrar su línea o compilar con
`module_NOMBRE_enabled=yes`.

Próximo paso: que `semilla-del-mundo` use este motor en lugar de descargar Godot.

## Compilar

Igual que Godot (ver [su documentación](https://docs.godotengine.org/en/4.7/contributing/development/compiling/)),
con Python 3 y SCons:

```
pip install scons
scons platform=linuxbsd target=editor -j4          # editor para Linux: bin/semilla.linuxbsd.editor.x86_64
scons platform=windows target=editor -j4           # editor para Windows (con MinGW o Visual Studio)
scons platform=linuxbsd target=template_release    # plantilla para exportar juegos
```

En GitHub, la compilación se lanza a mano (pestaña **Actions** → «Construir Semilla» → *Run workflow*) o al crear
una etiqueta `v*`, que además publica una versión con los archivos.
