# SENDA a.0.0.1.beta

Primera beta de campo. Publicada el 27 de noviembre de 2026. La edición distribuida corresponde a la etiqueta `a.0.0.1.beta-r1` y a `versionCode 2`. La revisión r1 recortó los trazados del paquete a los límites del mapa piloto.

## Ficha técnica

| Tema | Implementación |
| --- | --- |
| Compatibilidad | Android 6 (API 23) o posterior. Target SDK 34. |
| Ediciones | Desarrollo y Usuario. Cada una tiene su propio espacio de app. |
| Datos | SQLite local, fotos privadas y paquetes de mapa y catálogo JSON. |
| Mapa | Mina Clavero, Villa Cura Brochero y Nono. Cartografía vectorial OpenStreetMap, GPS y radar de 300 m. |
| Campo | Fichas, fotos, grabación GPS en servicio de primer plano, revisión de recorridos y diagnóstico. |
| Intercambio | ZIP de campo con GPX, fotos y eventos. Catálogo JSON con fichas y rutas verificadas para Usuario. |
| Usuario | Favoritos, búsqueda, perfil local y guía de ida o vuelta por un trazado publicado. |
| Distribución | APK firmadas para pruebas. El botón de versiones abre la página de GitHub. |

## Cómo funciona

La grabación guarda puntos con hora y precisión. Campo permite asociar una ruta con un destino y revisar acceso y dificultad. Usuario importa el catálogo elegido por el desarrollador y consulta el mapa incluido con o sin internet. El almacenamiento privado de Android se consulta desde la app. Para ver archivos en el gestor del teléfono, hay que exportarlos con el selector de destino.

## Alcance

La base inicial tiene cobertura piloto y el catálogo nace sin fichas verificadas. El seguimiento usa los trazados publicados y el GPS disponible. El perfil es local. Google Forms requiere configurar su URL. Los grupos y el sincronizado entre equipos quedan previstos para más adelante.

## Descargas

- [Usuario](SENDA-usuario-a.0.0.1.beta.apk)
- [Sumas SHA-256](SHA256SUMS.txt)
