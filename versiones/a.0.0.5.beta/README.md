# SENDA a.0.0.5.beta

**Creative Revveal** · Android 6 o posterior · Código Android 6 · 28 de noviembre de 2026.

| Edición | Qué incluye |
| --- | --- |
| Usuario | Mapa regional y rutas peatonales offline, Radar serrano, visor de localidades, catálogo, favoritos, comentarios y actualización por Wi‑Fi. |
| Negocio | Todo lo de Usuario, más ficha comercial, pin de entrada, foto y cola de envío a revisión. |
| Desarrollo | Relevamientos, GPX individual, respaldo ZIP, informes de calles, bandeja de revisión comercial y estado local BRAHAM. |

## Mapa, sensores y Campo

- El paquete offline de OpenStreetMap amplía la cobertura a 9.805 trazados y 71 localidades o etiquetas. Conserva satélite y capa aérea en el corredor con imagen disponible. Los nuevos datos cartográficos tienen fecha de origen 28/11/2026. [Fuentes](../../FUENTES.md)
- Radar serrano usa la brújula del teléfono para orientar referencias de Traslasierra. Muestra altitud GPS y, si hay barómetro, presión y altura relativa a una referencia que tomás vos. La pantalla de asistencia puede copiar coordenadas y preparar el marcador o un SMS.
- El mapa ofrece selector de localidad, actualización independiente por Wi‑Fi e integración con el selector de mapas de Android desde una ficha. Se mantiene el cálculo peatonal local. Ruta estimada y ruta verificada se identifican según su origen.
- Campo conserva el almacenamiento local, registra la calidad de muestras y permite extraer un GPX individual, el respaldo completo o informes GeoJSON. Los registros recuperados de una grabación interrumpida requieren revisión antes de publicarse.
- Tiempo y ríos abre fuentes oficiales. Esta versión carece de mediciones de caudal en vivo y pronósticos de tiempo de llegada de crecidas.

## Piloto conectado

El cliente consulta Supabase por Wi‑Fi. La migración habilita perfiles únicos, propuestas comerciales y revisión, catálogo aprobado y grupos privados. Negocio guarda la propuesta en cola con WorkManager. Grupos permite compartir un punto o actualizarlo mientras su pantalla está abierta y el usuario lo habilita. El catálogo manual y el mapa offline siguen disponibles sin cuenta.



## Verificación



## Distribución

Usuario y Negocio comparten los instaladores correspondientes. Al distribuir desde Desarrollo, se comparte la APK incorporada de Usuario o Negocio. El nuevo canal público permite actualizar dentro de la app. Quien usa la v4 debe instalar esta versión una vez desde el nuevo canal.

[Carteles y QR](../../qr/README.md) · [Ficha técnica PDF](ficha-tecnica.pdf)

## Descargas

- [Usuario](SENDA-usuario-a.0.0.5.beta.apk)
- [Negocio](SENDA-negocio-a.0.0.5.beta.apk)
- [Sumas SHA-256](SHA256SUMS.txt)
