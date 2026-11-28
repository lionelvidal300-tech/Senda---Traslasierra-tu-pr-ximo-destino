# Ficha técnica comparativa de SENDA a.0.0.5.beta

**Creative Revveal** · Traslasierra, Córdoba · Publicada el 28 de noviembre de 2026

**Versión anterior** `a.0.0.4.beta` · **Android mínimo** 6.0 (API 23) · **Código Android** 6 (antes 5) · **SDK objetivo** 34

SENDA amplía su mapa offline a la región de Traslasierra y suma Radar serrano, selector de localidades, exportación GPX individual y un piloto de cuentas, negocios y grupos. El nuevo canal público ya distribuye Usuario y Negocio. Las funciones conectadas del piloto requieren activar el esquema y habilitar cuentas en Supabase.

## Ediciones

| Edición | Paquete Android | Funciones |
| --- | --- | --- |
| Usuario | `ar.creativerevveal.senda` | Mapa, guía peatonal, catálogo, favoritos, Radar, asistencia, reportes y salidas en grupo. Comparte su propia APK. |
| Negocio | `ar.creativerevveal.senda.business` | Funciones de Usuario, ficha comercial con horarios, contacto, pin de entrada y foto local. Exporta la ficha en JSON para revisión manual o prepara un envío en cola para el piloto. Comparte Negocio o Usuario. |
| Desarrollo | `ar.creativerevveal.senda.dev` | Campo, importación de capas y catálogos, relevamiento GPS, revisiones de calles, GPX individual, respaldo ZIP, diagnósticos BRAHAM y bandeja del piloto comercial. Comparte las APK incorporadas de Negocio y Usuario. |

## Cambios frente a a.0.0.4.beta

| Área | a.0.0.4.beta | a.0.0.5.beta |
| --- | --- | --- |
| Mapa vectorial offline | Corredor de Mina Clavero, Cura Brochero y Nono. 3.408 trazados y 13 etiquetas. | Paquete regional con 9.805 trazados y 71 etiquetas cartográficas, entre ellas San Javier. Datos de OpenStreetMap del 28/11/2026. |
| Búsqueda y orientación | Buscador de lugares y calles, brújula en el mapa, pines por cercanía, Ultra zoom y guía peatonal local. | Conserva esas herramientas. Suma **Elegir localidad**, **Actualizar mapa de Traslasierra** por Wi‑Fi y un acceso desde la ficha para abrir un punto en otra app de mapas instalada. |
| Capas, paquetes e importación | Vectorial, satélite offline del corredor y vista aérea. Importación manual de SENDA, GeoJSON y ortofoto. | Conserva las capas y extiende la cobertura vectorial. La descarga regional está disponible en las tres ediciones. Desarrollo concentra la importación desde archivos o enlaces y la importación de imágenes aéreas. |
| Radar y altitud | Radar de lugares cercanos sobre el mapa. | Mantiene el radar de proximidad en **Capas** y agrega una pantalla de Radar serrano para orientar referencias en línea recta, consultar altitud GPS y medir presión y altura relativa en teléfonos con barómetro. |
| Asistencia y tiempo | Posición puntual compartible. | Permite copiar coordenadas con su margen estimado, abrir el marcador de emergencias o preparar un SMS con una posición reciente. **Tiempo y ríos** abre las fuentes oficiales de Córdoba y del SMN. |
| Campo y BRAHAM | Grabación GPS, almacenamiento local, revisiones de calles, catálogo manual, respaldo ZIP y GeoJSON. El respaldo ya podía contener GPX. | Suma una salida GPX individual desde la revisión de un recorrido. El panel **BRAHAM** de Desarrollo muestra el estado de GPS, rumbo, cartografía, almacenamiento y muestras del recorrido activo. |
| Perfil y grupos | Perfil local, modo invitado, códigos de salida locales e invitaciones o posiciones puntuales compartibles. | Conserva el modo local y suma cuentas piloto, nombres de usuario únicos y grupos privados por invitación. El seguimiento conectado se comparte de forma voluntaria mientras está abierta la pantalla de Grupos. |
| Negocios y catálogo | Borrador comercial exportado en JSON, revisión manual desde Desarrollo e importación de catálogos. | Conserva el circuito manual. Suma foto para la propuesta, cola con WorkManager, revisión con estados y descarga por Wi‑Fi del catálogo aprobado para consultarlo offline. Las funciones conectadas dependen del piloto. |
| Comentarios | Texto copiado al portapapeles para pegarlo en un formulario cuando estuviera configurado. | Abre el formulario de SENDA con motivo, comentario, modelo del teléfono y país ya completados. La persona revisa y confirma el envío en Google Forms. |
| Distribución | Tres APK firmadas, instaladores incorporados y actualizador preparado para el canal anterior. | Nuevo canal público de Usuario y Negocio, enlaces directos y dos QR verificados. El actualizador comprueba código Android, tamaño, SHA‑256, paquete y certificado antes de abrir el instalador. La APK de Desarrollo permanece en el canal privado. Se publican compilaciones de release con el certificado de la versión anterior. |
| Identidad visual | Interfaz Android nativa y marca SENDA. | Nuevo ícono vectorial y ajustes de paleta. Las pantallas nuevas se incorporan al renderizador Android existente. |

## Funcionamiento, datos y límites

- **Cobertura.** El paquete base abarca latitudes −32.35 a −31.30 y longitudes −65.35 a −64.75. Los trazados cuentan geometrías de calles, caminos y cursos de agua. El satélite y la vista aérea mantienen la cobertura del corredor con imagen disponible. La tarea semanal de GitHub Actions valida un candidato cartográfico antes de que se publique. [Fuentes cartográficas](../../FUENTES.md)
- **Sin conexión.** El mapa incluido, la búsqueda local, rutas peatonales, favoritos, Radar y Campo quedan disponibles en el teléfono. La guía distingue un itinerario calculado por la red peatonal de un trazado relevado y publicado. La posición y el rumbo dependen de la calidad de los sensores.
- **Registro de campo.** Los puntos de recorrido se guardan localmente con fecha y precisión. Una grabación recuperada tras una interrupción se revisa antes de publicarse. Para exportar un solo archivo, abrí **Campo → Recorridos guardados → Guardar GPX de este recorrido**.
- **Datos conectados.** La app accede al piloto por Wi‑Fi. La sesión queda cifrada con Android Keystore. El servidor distingue las fichas pendientes, aprobadas y con cambios solicitados. La bandeja de revisión requiere una cuenta autorizada. El catálogo aprobado se guarda localmente y se combina con catálogos importados.
- **Privacidad del grupo.** La salida conectada vence a las 8 horas. La interfaz muestra la última posición de cada integrante con una antigüedad de hasta 30 minutos. Al salir de la pantalla se detienen los envíos automáticos. La opción de ocultar la posición retira el último punto cuando hay conexión.
- **Alcance pendiente.** Tiempo y ríos ofrece enlaces oficiales. La medición de caudales en vivo y la predicción automática de crecidas quedan fuera de esta entrega. También quedan pendientes la fusión avanzada de sensores y la migración del motor a Compose y MapLibre.

## Activación y actualización

1. **Mapa, Radar y Campo** pueden utilizarse instalando la edición correspondiente.
2. **Negocios y grupos conectados** requieren aplicar la migración de Supabase, crear cuentas piloto y habilitar el rol de revisión. La migración y sus permisos fueron comprobados en PostgreSQL local. Al revisar esta ficha, el catálogo hospedado seguía pendiente de activación.
3. **Actualización desde a.0.0.4.beta.** Descargá manualmente la APK de tu edición desde el nuevo canal e instalala sobre la versión existente, sin desinstalarla. El mismo identificador y certificado conservan la compatibilidad con los datos locales. Las actualizaciones siguientes se consultan desde Usuario y Negocio por Wi‑Fi.

## Verificación

- Se ejecutaron 18 pruebas automatizadas por edición y Android Lint. Se probaron la lectura del mapa y de registros existentes, la exportación GPX y la navegación de pantallas a 360 dp.
- Se compararon las firmas de las tres APK con la versión anterior y se verificó la coincidencia byte a byte de los instaladores incorporados. Las dos descargas públicas, el manifiesto y los QR se verificaron desde el nuevo canal.
- La ejecución semanal de cartografía generó un paquete candidato validado. La medición de rendimiento, brújula y precisión GPS en dispositivos físicos sigue pendiente.

[Carteles y QR](../../qr/README.md) · [Resumen de la release en PDF](ficha-tecnica.pdf) · [Ficha de a.0.0.4.beta](../a.0.0.4.beta/README.md)

## Descargas

- [Usuario](SENDA-usuario-a.0.0.5.beta.apk)
- [Negocio](SENDA-negocio-a.0.0.5.beta.apk)
- [Sumas SHA-256](SHA256SUMS.txt)
