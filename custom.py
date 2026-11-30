# Opciones de compilación del motor Semilla (SCons lee este archivo solo).
#
# Se apagan los módulos de Godot que la Semilla no usa: el motor queda más pequeño
# y compila más rápido. Si un mundo o una herramienta llega a necesitar alguno,
# basta con borrar su línea (o compilar con module_NOMBRE_enabled=yes).
#
# Se conservan, entre otros: gdscript, gltf (modelos y avatares), openxr (realidad
# virtual), mbedtls (cifrado TLS), websocket (protocolo propio), multiplayer,
# ogg/vorbis/mp3 (sonidos), jpg/png/svg/webp (imágenes), regex, zip (paquetes
# .semilla), las fuentes (freetype, text_server_*), la física y los compresores de
# texturas que usa el editor al importar.

module_camera_enabled = "no"             # cámaras del dispositivo
module_csg_enabled = "no"                # formas CSG
module_enet_enabled = "no"               # red interna de Godot: la Semilla usa su protocolo propio
module_fbx_enabled = "no"                # importar FBX (la Semilla usa glTF)
module_gridmap_enabled = "no"
module_interactive_music_enabled = "no"
module_jsonrpc_enabled = "no"
module_lightmapper_rd_enabled = "no"     # horneado de luces
module_mobile_vr_enabled = "no"          # VR de móvil (la Semilla usa OpenXR)
module_navigation_2d_enabled = "no"
module_navigation_3d_enabled = "no"      # los enemigos se mueven con su propia lógica
module_noise_enabled = "no"
module_objectdb_profiler_enabled = "no"
module_theora_enabled = "no"             # vídeo
module_upnp_enabled = "no"
module_vhacd_enabled = "no"              # descomposición convexa al importar
module_visual_shader_enabled = "no"
module_webrtc_enabled = "no"
module_webxr_enabled = "no"
module_xatlas_unwrap_enabled = "no"      # mapas UV para horneado de luces
