# SENDA a.0.0.3.beta

Beta de diseño y distribución entre teléfonos. Publicada el 27 de noviembre de 2026. Etiqueta `a.0.0.3.beta`, `versionCode 4`.

## Ficha técnica

| Tema | Implementación |
| --- | --- |
| Compatibilidad | Android 6 o posterior. Mantiene identificadores, almacenamiento y firma de Desarrollo y Usuario. |
| Interfaz | Portada fotográfica, categorías, fichas completas con minimapa, barra inferior, directorio y logo SENDA. |
| Mapa | Relieve Terrarium reducido y opcional, marcadores con ficha inferior, caché y brújula. |
| Ultra zoom | Límite superior separado, cuadrícula métrica y fijación al punto de ubicación. El usuario puede soltar el seguimiento. |
| U.P. y radar | Solicitud de lecturas más frecuentes y suavizado visual. El radar busca lugares entre 150 y 450 m según la calidad informada por Android. |
| Rastro | Hasta 240 muestras locales si el usuario habilita el registro mientras usa el mapa. Puede pausarlo o borrarlo. |
| Descargas | Los mapas que descarga la app usan la red Wi-Fi activa. Los mapas importados y el GPS pueden usarse sin conexión. |
| APK compartida | Desarrollo extrae la APK firmada de Usuario incluida en el paquete. Usuario comparte la APK que tiene instalada. |
| Negocios | Directorio, filtros, ficha con ubicación y registro en Desarrollo. El envío de solicitudes comerciales y grupos son vistas previas. |

## Cómo funciona

En **Perfil → Compartir APK de usuario**, ambas ediciones comparten el instalador de Usuario mediante el selector del sistema. Los perfiles, fichas, catálogos, fotos y rastros locales tienen sus propios flujos de exportación. **Buscar actualizaciones** en esta compilación abre la página de versiones que se incorporó a esa APK.

En Mapa, **Ultra zoom** amplía cómo se dibuja la posición y el círculo claro sigue mostrando la incertidumbre. El radio del radar determina qué fichas se muestran cerca. El acceso a ubicaciones y negocios depende del contenido publicado en el catálogo.

## Verificación

Pasaron 9 pruebas automatizadas por edición. Se verificaron la firma respecto de la beta anterior y la igualdad de la APK de Usuario incluida dentro de Desarrollo con el instalador de Usuario publicado. Las capturas de ficha y comercio contienen ejemplos ilustrativos. Quedó pendiente medir rendimiento y GPS en un teléfono de gama baja.

## Descargas

- [Usuario](SENDA-usuario-a.0.0.3.beta.apk)
- [Sumas SHA-256](SHA256SUMS.txt)
