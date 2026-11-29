# SENDA a.0.0.7.beta

**Creative Revveal** · Traslasierra, Córdoba · 29 de noviembre de 2026

**Android mínimo** 6.0 (API 23) · **Código Android** 8 · **Versión anterior** a.0.0.6.beta

Esta entrega mejora recuperación, registro GPS, actualizaciones, envío comercial y privacidad. Conserva el diseño y la cartografía regional de la versión anterior.

## Ediciones y distribución

| Edición | Identificador | Distribución |
| --- | --- | --- |
| Usuario | `ar.creativerevveal.senda` | Canal público |
| Negocio | `ar.creativerevveal.senda.business` | Canal público |
| Desarrollo | `ar.creativerevveal.senda.dev` | Release privada |
| Diagnóstico | `ar.creativerevveal.senda.diagnostico` | Release privada, instalación independiente |

Los identificadores y el certificado de las tres ediciones anteriores se conservan. Diagnóstico usa el mismo certificado en un paquete propio. Desde Desarrollo y Diagnóstico se siguen compartiendo únicamente las APK de Usuario o Negocio que incluyen.

## Funcionamiento

- **Recuperación de Campo.** Abre respaldos ZIP de SENDA y muestra una vista previa de recorridos y revisiones de mapa antes de importar. Inserta los elementos nuevos en una transacción y salta los identificadores ya guardados. Los recorridos restaurados quedan pendientes de verificar. Las fichas y fotos se conservan en el ZIP original.
- **Registro GPS.** Si se apaga el GPS durante una grabación activa, Campo la mantiene en pausa y espera a que vuelva. Las muestras anteriores siguen guardadas. GPX separa segmentos cuando detecta intervalos de dos minutos o más o fechas que retroceden.
- **Envío comercial.** La cola queda vinculada a la cuenta que guardó la ficha. WorkManager reintenta problemas temporales. Para permisos, sesión o esquema pendientes, mantiene el borrador y muestra cómo reintentar.
- **Instalación.** La app vuelve a verificar paquete, versión y firma de la APK guardada después del paso de permisos de Android. Si el archivo salió de la caché, pide volver a descargarlo.
- **Grupos.** El cliente valida la frescura del GPS antes de enviar. Con la migración v7, el servidor rechaza posiciones antiguas o fuera de orden. Los puntos de seguimiento son visibles hasta 60 segundos y los puntos manuales hasta 10 minutos. Solo los miembros de la salida pueden consultar los puntos mientras son visibles.
- **SENDA Diagnóstico.** Tiene las herramientas de Desarrollo y analiza respaldos o la instalación actual desde Campo. El resumen comparte conteos de registros e indicadores GPS. La acción Compartir resumen abre el selector de Android, donde se puede elegir ChatGPT si está instalado. El análisis se calcula localmente.

## Activación y verificación

Las funciones conectadas requieren el esquema inicial, la migración de la v7 y cuentas piloto. Se probaron ambas migraciones y sus permisos en PostgreSQL local. El SQL Editor de la cuenta se usa para activar el servicio en vivo.



La verificación incluye la lectura de respaldos anteriores, recuperación transaccional, conservación de muestras al repetir un archivo, segmentación GPX y reglas de propiedad y reintento. Las firmas y archivos de distribución se comparan contra la versión anterior. La validación de GPS y rendimiento en teléfonos físicos queda pendiente.

[Carteles y QR](../../qr/README.md) · [Ficha técnica PDF](ficha-tecnica.pdf)

## Descargas

- [Usuario](SENDA-usuario-a.0.0.7.beta.apk)
- [Negocio](SENDA-negocio-a.0.0.7.beta.apk)
- [Sumas SHA-256](SHA256SUMS.txt)
