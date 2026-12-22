# Changelog

Todos los cambios relevantes de este DTBlock se documentan en este fichero siguiendo [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y [Versionado Semántico](https://semver.org/lang/es/).

## [1.0.3] - 2026-12-22

### Cambiado
- Actualizada imagen `ml_template` a `sarcaceamsa/platgdia-ceamsa-mcp_ml_central:1.0.3` (`tensorflow/tensorflow:2.21.0-gpu`, `keras 3.16.0`, `numpy>=2.0.0`, `pandas>=2.2.2`, `scikit-learn>=1.5.0`, `xgboost>=2.1.0`).

## [1.0.2] - 2026-12-22

### Cambiado
- Actualizada imagen `ml_template` a `sarcaceamsa/platgdia-ceamsa-mcp_ml_central:1.0.2` (`transformers 5.27.1` con 0 CVEs y `wheel`/`urllib3` actualizados).

## [1.0.1] - 2026-12-21

### Cambiado
- Actualizadas todas las imágenes a `:1.0.1` en `docker-compose.yml` y `dtblock.yml`.
- Añadido `depends_on` con `condition: service_healthy` en `docker-compose.yml`.
- Añadido fichero `LICENSE` (Propietaria CEAMSA).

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
