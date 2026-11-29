# SENDA a.1.0.0.beta

**Creative Revveal** · Android 6 o posterior · Código Android 10 · Versión anterior a.0.0.8.beta

## Instalación y modos

El instalador público actualiza el paquete `ar.creativerevveal.senda` y mantiene su base local. Ambos QR de descarga dan acceso al mismo instalador. Desde **Perfil → Modos de SENDA** elegí el espacio de trabajo.

| Modo | Funcionamiento |
| --- | --- |
| Usuario | Explorar y navegar en Traslasierra, atlas del mundo, guardados, Mi viaje, tiempo y alertas, chat Bluetooth, brújula, radar y asistencia. |
| Negocio | Funciones de Usuario, borrador comercial, importación de una ficha JSON, selección de la entrada y envío por Wi-Fi. |
| Desarrollo | Funciones de Usuario y herramientas de Campo para registrar rutas y fichas, revisar calles, exportar GPX, respaldar y revisar propuestas. |
| Diagnóstico | Funciones de Desarrollo más análisis de respaldos e instalación, reportes locales y verificación de servicios por Wi-Fi. |

En la APK pública, Supabase valida el rol revisor antes de habilitar Desarrollo o Diagnóstico. La autorización se conserva en memoria hasta ocho horas y se borra al cerrar la sesión. Para abrir un modo interno después de reiniciar la app, verificá otra vez por Wi‑Fi. La revisión de propuestas vuelve a validar el permiso en el servidor. La release privada conserva las APK de compatibilidad de Negocio, Desarrollo y Diagnóstico con los identificadores y firmas previos.

## Mapas

Traslasierra abre por defecto. Usa 127 localidades y parajes, 8.507 trazados, 1.182 referencias comerciales y 337 paradas y terminales locales. Conserva el cálculo regional offline a pie, en bicicleta, auto y moto. El GPS, el modo brújula, el ultra zoom y el rastro local conservan su flujo habitual.

Abrí **Mapa → Capas → Mapa del mundo** o **Perfil → Mapa del mundo**. El atlas de 242 países y territorios se instala completo. Elegí **País o coordenadas** para concentrar la vista en un país o ir a un punto. Para ver calles mundiales, activá **Capas → Calles en línea por Wi‑Fi**. El atlas offline contiene límites, nombres y una vista de conjunto. El detalle de calles global usa OpenStreetMap y la navegación offline detallada sigue en los mapas compatibles de SENDA. La app conserva una caché acotada de mosaicos vistos, sujeta a la vigencia de la fuente.

## Chat cercano y viaje

**Perfil → Chat Bluetooth** usa Bluetooth clásico y exige vincular ambos dispositivos en Android. Los dos eligen el otro teléfono en SENDA. Uno elige **Esperar** y el otro **Conectar**. El enlace usa la conexión segura de Android y guarda hasta 60 mensajes por interlocutor reciente en el teléfono. La conversación se cierra al salir de la pantalla. Los mensajes y el historial se pueden borrar localmente.

Desde una ficha elegí **Agregar a Mi viaje** para distribuir hasta 36 paradas entre cuatro días y consultarlas sin conexión. **Escuchar la ficha** lee la descripción con una voz instalada en español. El aviso de desvío se configura en **Perfil → Ajustes** y acompaña el seguimiento activo de un trazado. Radar calcula la salida del sol, el ocaso y el crepúsculo civil desde la ubicación reciente y sin consultar un servidor.

## Migración y servicios

Si venís de una edición con otro identificador, podés actualizar esa edición con su APK de compatibilidad sin perder su almacenamiento. Para pasar al instalador unificado, exportá la ficha de Negocio y volvé a importarla en **Mi negocio**. En Campo, el ZIP permite recuperar recorridos y revisiones. Guardá el respaldo original con sus archivos adjuntos y mantené la edición anterior instalada hasta revisar tus datos.

El pronóstico y el catálogo en línea requieren Wi-Fi. Los avisos CAP del SMN llevan la fecha del último boletín y el estado de la cobertura. El alcance del piloto Supabase sigue en su zona habilitada. El colectivo muestra paradas registradas. Horarios y combinaciones requieren una fuente de transporte vigente. Las pruebas automatizadas incluyen el renderizado en pantallas compactas, los límites del atlas, el protocolo de mensajes y el control de modos. La validación física Bluetooth, GPS y de cuentas piloto se realiza con dos teléfonos.

[Fuentes y licencias](../../FUENTES.md) · [Ficha técnica PDF](ficha-tecnica.pdf)

## Alcance verificado

| Idea del proyecto | Cobertura de esta entrega |
| --- | --- |
| Mapa mundial, concentración por país y datos offline | Atlas mundial simplificado offline, calles por Wi-Fi y cartografía offline detallada de Traslasierra. |
| Rutas, sensores y asistencia | Guía a pie, bici, auto y moto en la red regional, rumbo, radar, precisión estimada, rastro GPS, GPX, horarios solares, SMS preparado y marcador de emergencias. |
| Grupo y conectividad | Ubicación temporal en salidas piloto por Wi-Fi y chat Bluetooth directo. La prueba integral requiere dos teléfonos. |
| Contenido turístico | Fichas, referencias OSM, favoritos, itinerario manual, filtros, lectura local de descripciones y aviso al apartarse del trazado. |
| Operación y mantenimiento | Roles, verificación en el servidor, borradores, publicación comercial, importación, respaldos, diagnóstico local y distribución por APK y QR. |
| Datos adicionales para ampliar la guía | Horarios y combinaciones de colectivos, estado en vivo de vados y guardavidas y cobertura de detalle offline mundial requieren fuentes de operación verificadas. |
| Ideas de contenido y hardware que siguen abiertas | Realidad aumentada de cumbres, panorámicas 360°, relieve 3D solar, reconocimiento visual, Wear OS, balizas, agenda alimentada por prestadores y tienda de reservas. |

Los tiempos de rutas y las condiciones de acceso cambian en territorio. Los horarios solares son aproximados. La aplicación nunca interpreta un boletín parcial del SMN como una confirmación de buen tiempo.

## Descargas

- [Usuario](SENDA-usuario-a.1.0.0.beta.apk)
- [Sumas SHA-256](SHA256SUMS.txt)
