# SENDA · Mapas offline de Traslasierra

Índice de descargas para SENDA 0.4. Comprende los departamentos cordobeses de San Alberto y San Javier. El índice diferencia la vista regional, zonas de detalle y sectores combinables.

`manifest.json` describe la cobertura, las capas, el catálogo y las imágenes ilustrativas disponibles. Cada componente tiene su tamaño y su SHA-256. Un cambio de mapa o catálogo genera un archivo nuevo en `blobs/`. Los clientes reutilizan los componentes cuyo hash ya verificaron y conservan el paquete instalado si falla una actualización.

Los mapas y datos geográficos proceden de [OpenStreetMap](https://www.openstreetmap.org/copyright) bajo ODbL 1.0. Las divisiones se contrastaron con [Georef e IGN](https://www.argentina.gob.ar/georef). El relieve deriva de Mapzen Terrain Tiles. Las fichas describen lo publicado por las fuentes en la fecha del índice. Las imágenes de portada ilustran los lugares.

El actualizador se ejecuta con `python3 tools/actualizar.py` y Pillow. Consulta las vías, los ríos y los lugares publicados en OpenStreetMap. Escribe el índice después de validar todas las respuestas. Cada cambio se guarda bajo su hash, de modo que una revisión anterior sigue usable cuando una actualización falla.
