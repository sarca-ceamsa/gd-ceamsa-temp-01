# Changelog

Todos los cambios relevantes de este DTBlock se documentan en este fichero siguiendo [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y [Versionado Semántico](https://semver.org/lang/es/).

## [1.0.0] - 2026-12-01

### Añadido
- Estructura inicial del repositorio `dtblock-ceamsa-temperatura-iot` con ramas `main` y `develop`.
- Documentación técnica en `README.md` y manifest `dtblock.yml`.
- Plantilla de variables de entorno `.env.example`.
- Especificación de interfaces en `docs/openapi.yaml` y `docs/schemas/tags.schema.json`.
- Caso de uso de ejemplo en `examples/` con los 13 tags de entrada y `3_TT075` de salida.
- Plantilla de reporte de incidencias en `.github/ISSUE_TEMPLATE/bug_report.md`.

### Cambiado
- Sustitución de etiquetas `:latest` por versión fija `:1.0.0` en `docker-compose.yml`.
- Externalización de credenciales y URLs sensibles mediante variables de entorno en `docker-compose.yml`.
