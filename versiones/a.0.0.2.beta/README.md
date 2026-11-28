# SENDA a.0.0.2.beta

Beta de rumbo, persistencia y trabajo de campo. Publicada el 27 de noviembre de 2026. Etiqueta `a.0.0.2.beta`, `versionCode 3`.

## Ficha técnica

| Tema | Implementación |
| --- | --- |
| Compatibilidad | Android 6 o posterior. Se conservan los identificadores y el certificado de la edición anterior. |
| Datos | Migración de esquema SQLite 1 a 2. Conserva fichas, muestras, recorridos, preferencias y perfil guardados. |
| Mapa | Proyección Mercator elipsoidal y caché de la imagen base. Controles flotantes con rumbo y seguimiento. |
| Brújula | Sensor de orientación o acelerómetro y magnetómetro. Corrección por declinación hacia el norte geográfico. |
| GPS | Filtro de lecturas antiguas y saltos. La guía usa ±25 m o mejor y pausa si empeora la lectura. |
| Campo | Contadores de fichas, recorridos y muestras. Revisión de calles con vía cercana y traza asociada, si se dispone de ellas. |
| Archivos | Exportación ZIP, catálogo, mapa activo y GeoJSON. Android 10+ guarda en Descargas/SENDA. En Android 6–9 se elige destino. |

## Cómo funciona

Tocá **N ↑** para girar el mapa según el teléfono y **◎** para centrar la ubicación. Una lectura de rumbo poco confiable deja el mapa en la última orientación. En **Campo → Mis datos**, revisá los contadores o guardá un respaldo. Mantené pulsado un tramo para guardar una observación y mostrar la traza recorrida en color terracota.

La comparación con OpenStreetMap devolvió las mismas geometrías de la zona piloto. Las observaciones de campo se conservan como capa local y se exportan para revisión.

## Verificación

Se probaron de forma automatizada la migración SQLite, la importación de mapas y catálogos, el guardado y exportación y la grabación con GPS simulado. La precisión de campo depende del dispositivo y del entorno.

## Descargas

- [Usuario](SENDA-usuario-a.0.0.2.beta.apk)
- [Sumas SHA-256](SHA256SUMS.txt)
