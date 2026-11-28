# Ficha técnica de SENDA a.0.0.6.beta

**Creative Revveal** · Traslasierra, Córdoba · 28 de noviembre de 2026

**Android mínimo** 6.0 (API 23) · **SDK objetivo** 34 · **Código Android** 7 · **Versión anterior** a.0.0.5.beta

## Interfaz y navegación

| Pantalla | Qué cambia |
| --- | --- |
| Inicio | Portada con fotografía, búsqueda, categorías adaptadas a dos columnas en pantallas chicas y acceso directo al mapa. Artesanías abre su propia categoría. |
| Mapa | Controles de rumbo, GPS y zoom separados. El botón Radar abre Radar serrano. En Capas se controla el radar de proximidad y la visibilidad de comercios. La ficha de un pin tiene cierre y acciones en su propia fila. |
| Explorar y Negocios | Tarjetas con rubro, localidad y procedencia, filtros y búsqueda por nombre o localidad. El directorio se pagina de doce en doce. |
| Ficha de lugar | Cabecera, procedencia, datos de acceso y minimapa. **Cómo llegar** es la acción fija. Abrir un punto en otra app de mapas queda en el bloque de ubicación. |
| Radar serrano | Vista con paisaje, indicador de rumbo y tarjeta de lecturas del dispositivo. Conserva brújula, altitud GPS, barómetro compatible y asistencia. |
| Grupos, Perfil y Ajustes | Invitación local y salida conectada en bloques distintos. Perfil local primero, con bloques para el piloto y para la aplicación. Ajustes tiene controles de mapa y GPS. |
| Campo | Registro GPS destacado, secciones para observaciones, asistencia, datos, publicación y diagnóstico. |
| Mi negocio | Resumen y guardado de borrador al principio, campos con etiquetas visibles y bloques para entrada y revisión. |

## Cartografía y directorio offline

- Se incorporan **1.564 referencias comerciales** de OpenStreetMap, tomadas del extracto de Geofabrik Argentina del **27/11/2026 21:21 UTC**. Se pueden buscar sin cuenta, abrir en el mapa y guardar como favoritas.
- El directorio incluye 583 alojamientos, 498 comercios, 356 lugares de gastronomía, 114 servicios, 7 referencias de artesanías y 6 de ferias. Los puntos de edificios representan una posición aproximada. La etiqueta **Referencia de OpenStreetMap** indica origen, no validación en campo ni estado comercial en vivo.
- SENDA mantiene los catálogos locales y del piloto. Si aparece una ficha publicada con el mismo nombre y a menos de 150 m, tiene prioridad sobre la referencia. La ficha de referencia enlaza el objeto original en OpenStreetMap.
- La capa satelital y el relieve se dibujan en el corredor georreferenciado dentro del mapa regional. El mapa vectorial sigue cubriendo el resto de la zona. Los pines muy cercanos se separan al acercar el mapa.
- El Radar de proximidad del mapa y Radar serrano son controles independientes. El Radar serrano presenta referencias en línea recta. La guía de caminata usa el trazado del mapa.

[Fuentes cartográficas y licencias](../../FUENTES.md)

## Distribución y verificación

Las tres ediciones mantienen sus paquetes Android y el certificado de la versión anterior. Usuario y Negocio descargan desde el canal público. Desarrollo se distribuye desde el repositorio privado. **Perfil → Códigos QR de SENDA** ya apunta al canal público vigente.

Se verifican los flujos en las tres ediciones, las pantallas a 320 y 360 dp y a 135 % de letra, el tamaño y la separación de controles en mapa, el filtro Artesanías, la lectura offline del directorio, la firma y los instaladores incorporados. Queda pendiente la prueba de GPS, brújula y rendimiento en teléfonos físicos.

El backend del piloto conserva su esquema y requiere activación para las funciones online. La interfaz y el directorio offline están disponibles instalando la APK.



[Carteles y QR](../../qr/README.md) · [Resumen PDF](ficha-tecnica.pdf)

## Descargas

- [Usuario](SENDA-usuario-a.0.0.6.beta.apk)
- [Negocio](SENDA-negocio-a.0.0.6.beta.apk)
- [Sumas SHA-256](SHA256SUMS.txt)
