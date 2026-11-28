# SENDA a.0.0.4.beta

Android 6 o posterior · Código Android 5 · Creative Revveal.

## Ediciones

| Edición | Identificador | Uso y distribución |
| --- | --- | --- |
| Usuario | `ar.creativerevveal.senda` | Mapa, catálogo, rutas, favoritos y salida local. Comparte su APK de Usuario. |
| Negocio | `ar.creativerevveal.senda.business` | Incluye Usuario y suma un borrador comercial con horarios, contacto y entrada en el mapa. Comparte su APK de Negocio o la APK incorporada de Usuario. |
| Desarrollo | `ar.creativerevveal.senda.dev` | Mantiene las funciones de campo y puede importar propuestas comerciales para verificar. Comparte las APK firmadas de Negocio y Usuario que trae incorporadas. |

Desarrollo y Usuario conservan su firma e identificador de la versión anterior. Negocio tiene datos locales propios. El archivo JSON de Negocio se envía manualmente a Desarrollo. La ficha se publica mediante el flujo de catálogo de campo.

## Mapa y navegación

- **Capas**. Mapa vectorial, satélite offline del piloto y vista aérea que conserva el zoom. La vista aérea combina la imagen con calles y pines. Puede usar una ortofoto georreferenciada importada.
- **Pines**. Se muestran gradualmente según el zoom y la cercanía al GPS. El control en Capas permite mostrar todos.
- **Ultra zoom**. Reutiliza geometrías vectoriales indexadas y evita rasterizar la base cuando el GPS mueve el centro a gran aumento.
- **Buscar lugar o calle**. Busca por nombre en el catálogo y el mapa activo. **Ir a pie** calcula una ruta estimada por la red peatonal guardada, desde una lectura de GPS de ±25 m o mejor. La ruta relevada sigue disponible cuando fue publicada para ese destino. La guía muestra la distancia restante y el rumbo. Los cierres, los obstáculos y el acceso real dependen del terreno.
- **Otros mapas**. Importa paquetes SENDA o GeoJSON con líneas, multilíneas y puntos con nombre, siempre en WGS84. Los tramos de GeoJSON se usan para guiar cuando tienen `walkable: true` o `foot: "yes"` y acceso permitido. El relevamiento comercial continúa centrado en Traslasierra.
- **Imagen aérea**. El archivo `senda-raster` requiere esquema 1, `projection: "EPSG:3395"`, límites `[sur, oeste, norte, este]`, atribución y la imagen rectificada en Base64. [Datos y licencias](../../FUENTES.md)

## Actualizaciones y QR

Usuario y Negocio consultan el manifiesto por Wi-Fi. SENDA muestra las novedades si hay un código superior, verifica tamaño, SHA-256, paquete y firma, y entrega la APK al instalador de Android. Desarrollo permite seleccionar una APK descargada del repositorio privado. Android solicita confirmar la instalación.

Las salidas en grupo guardan el código y permiten enviar una invitación o una posición puntual. El seguimiento compartido en vivo requiere un servicio que esta entrega todavía no incorpora.

[Carteles y códigos QR](../../qr/README.md)

## Verificación

Compilación, análisis estático y pruebas automatizadas de las tres ediciones. Se compararon los instaladores incorporados con las APK de distribución y las firmas con las versiones anteriores. Se comprobó lectura de los dos QR. Quedan por validar con teléfonos la fluidez, precisión GPS e instalación desde el canal público cuando esté accesible.

## Descargas

- [Usuario](SENDA-usuario-a.0.0.4.beta.apk)
- [Negocio](SENDA-negocio-a.0.0.4.beta.apk)
- [Sumas SHA-256](SHA256SUMS.txt)
