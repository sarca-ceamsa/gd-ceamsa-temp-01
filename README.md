# dtblock-ceamsa-temperatura-iot

Componente DTBlock de CEAMSA para la ingesta de señales de planta, almacenamiento en base de datos relacional, inferencia predictiva y visualización de la temperatura del agua de dispersión de cáscara (`3_TT075`) dentro de la plataforma PlatGDIA (T4.2).

- **Identificador:** `gd-ceamsa-temp-01`
- **Socio:** CEAMSA
- **Versión:** `1.0.0` (borrador)
- **Categoría:** Procesamiento / IA Predictiva
- **Repositorio:** https://github.com/sarca-ceamsa/dtblock-ceamsa-temperatura-iot

## Arquitectura y servicios

El despliegue se define en `docker-compose.yml` sobre una red interna `backend` con los siguientes servicios:

| Servicio | Imagen | Puertos | Descripción |
| :--- | :--- | :--- | :--- |
| `mariadb` | `sarcaceamsa/platgdia-ceamsa-mariadb` | `3306` | Base de datos MariaDB (`platgdia_ceamsa`) para almacenamiento de tags y predicciones. |
| `tag_configurator` | `sarcaceamsa/platgdia-ceamsa-tag-configurator` | `9000` | Servicio de configuración y publicación del mapeo de tags (`Tags.json`). |
| `collector_api` | `sarcaceamsa/platgdia-ceamsa-api-collector` | `7700` (interno) | Cliente de ingesta periódica desde la API de origen (`MAVAL.PPAONLINE.API`). |
| `api` | `sarcaceamsa/platgdia-ceamsa-api` | `8000` | API REST de acceso y persistencia sobre MariaDB. |
| `ml_template` | `sarcaceamsa/platgdia-ceamsa-mcp_ml_central` | `5000`, `9600` | Servicio de inferencia (`dtblock.run(predict)`) con soporte GPU NVIDIA. |
| `grafana` | `sarcaceamsa/platgdia-ceamsa-grafana` | `3000` | Interfaz de visualización (`grafana_dashboard_comparativa.json`). |

## Modelo e interfaz de datos

El modelo alojado en `ml_models/Digital Twin Temperatura ML/` implementa una arquitectura Transformer de regresión (`lstm_steps: 10`).

### Variables de entrada

| Tag | Unidad | Tipo |
| :--- | :--- | :--- |
| `3_FT385_Caudal_Agua_Dispersion_L_h` | L/h | `float` |
| `3_LT051_Nivel_TK005_Dilucion_Cascara_L` | L | `float` |
| `3_LT390_Nivel_Tanque_3_TK390_Agua_Recogida_Lavado_` | L | `float` |
| `3_P051_Velocidad_Salida_TK005_Dispersion_Hz` | Hz | `float` |
| `3_P390_Velocidad_Agua_Cocciones_Hz` | Hz | `float` |
| `3_P395_Velocidad_Bomba_Envío_Agua_3_TK390_a_3_TK24` | Hz | `float` |
| `3_PT535_Presión_Agua_Caliente_Lavados_3_FN460_FN47` | bar | `float` |
| `3_TT391_Temperatura_TK390_Agua_Recogida_Lavado_Tel` | °C | `float` |
| `3_TT503_Temperatura_3_TK503_Agua_Caliente_ºC` | °C | `float` |
| `C1_P075_Velocidad_Agua_Calentamiento_Intercambiado` | Hz | `float` |
| `Caudal_3_FT535_Caudal_agua_caliente_entrada_filtro` | L/h | `float` |
| `Presión_C3_PT000_Colector_general_de_vapor` | bar | `float` |
| `Temperatura_Entrada_Agua_Caliente_Intercambiadores` | °C | `float` |

### Variable de salida

| Tag | Unidad | Tipo |
| :--- | :--- | :--- |
| `3_TT075_Temperatura_Agua_Dispersión_Cáscara_ºC` | °C | `float` |

## Interfaces expuestas

- **API REST de datos (`api`):** `http://localhost:8000`
- **Configurador de tags (`tag_configurator`):** `http://localhost:9000/Tags.json`
- **Servicio de inferencia ML (`ml_template`):** `http://localhost:5000`, `http://localhost:9600`
- **Grafana (`grafana`):** `http://localhost:3000`

La especificación OpenAPI y el esquema JSON de configuración se encuentran en `docs/openapi.yaml` y `docs/schemas/tags.schema.json`.

## Variables de entorno

| Variable | Servicio(s) | Función |
| :--- | :--- | :--- |
| `MARIADB_ROOT_PASSWORD`, `MARIADB_DATABASE`, `MARIADB_USER`, `MARIADB_PASSWORD` | `mariadb` | Inicialización de instancia y credenciales de base de datos. |
| `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME` | `tag_configurator`, `collector_api`, `api`, `ml_template`, `grafana` | Parámetros de conexión a MariaDB (`mariadb:3306`). |
| `API_BASE_URL`, `API_NUM_STEPS` | `collector_api` | Endpoint de origen de datos y granularidad de lectura (`UnMinuto`). |
| `TAGS_URL`, `ML_MAPPING_URL` | `collector_api`, `ml_template` | Ruta al descriptor de tags (`http://tag_configurator:9000/Tags.json`). |
| `STORAGE_API_URL`, `API_URL` | `collector_api`, `ml_template` | Dirección interna del servicio `api` (`http://api:8000`). |
| `COLLECTOR_URL` | `ml_template` | Dirección interna del servicio `collector_api` (`http://collector_api:7700`). |
| `SCAN_INTERVAL`, `LOOKBACK_SEC` | `collector_api` | Periodo de muestreo (`60` s) y ventana temporal (`300` s). |
| `MODEL_PATH`, `SCALER_INPUT_PATH`, `SCALER_OUTPUT_PATH` | `ml_template` | Rutas internas del modelo y escaladores montados desde `./ml_models`. |
| `GF_SECURITY_ADMIN_USER`, `GF_SECURITY_ADMIN_PASSWORD` | `grafana` | Credenciales de administración de Grafana. |

## Requisitos

- Docker Engine y Docker Compose v2+.
- NVIDIA Container Toolkit y GPU NVIDIA accesible para el servicio `ml_template`.
- Conectividad de red desde `collector_api` hacia `API_BASE_URL`.

## Despliegue

```bash
git clone https://github.com/sarca-ceamsa/dtblock-ceamsa-temperatura-iot.git
cd dtblock-ceamsa-temperatura-iot
cp .env.example .env
docker compose up -d
```

Una vez iniciados los contenedores, el panel comparativo puede importarse en Grafana desde `grafana_dashboard_comparativa.json`.

## Contenido del repositorio

- `dtblock.yml`: manifest descriptivo del DTBlock.
- `docker-compose.yml`: definición de servicios, volúmenes, puertos y red.
- `.env.example`: plantilla de variables de entorno requeridas.
- `CHANGELOG.md`: registro de versiones.
- `docs/`: especificación OpenAPI (`openapi.yaml`) y esquemas JSON (`schemas/tags.schema.json`).
- `examples/`: archivos de ejemplo y guía rápida de ejecución.
- `grafana_dashboard_comparativa.json`: definición del dashboard de comparativa real vs. predicción.
- `tag-config.png`: captura de referencia de configuración de tags.
- `ml_models/Digital Twin Temperatura ML/`: artefactos del modelo (`config.json`, `model.keras`, `scaler.pkl`, `scaler_y.pkl`).
- `ml_template/`: plantilla de ejecución (`predictor.py`, `params.json`, `required_tags.json`, `output_tags.json`).

## Puntos pendientes previos a la publicación oficial

- Etiquetar y publicar las imágenes `sarcaceamsa/platgdia-ceamsa-*` con tag `:1.0.0` en Docker Hub.
- Verificar los requisitos de Fase 6 de seguridad en los `Dockerfile` (ejecución con usuario no root, ausencia de secretos en imagen y análisis Trivy sin vulnerabilidades `CRITICAL`/`HIGH`).
