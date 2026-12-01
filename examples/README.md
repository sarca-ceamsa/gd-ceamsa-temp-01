# Ejemplo de uso — `dtblock-ceamsa-temperatura-iot`

Este directorio contiene la configuración mínima de ejemplo para desplegar el DTBlock y verificar la predicción de `3_TT075_Temperatura_Agua_Dispersión_Cáscara_ºC`.

## Pasos de ejecución

1. Copiar `.env.example` a `.env` en la raíz del repositorio y ajustar las credenciales y `API_BASE_URL`:
   ```bash
   cp .env.example .env
   ```

2. Iniciar la pila de servicios:
   ```bash
   docker compose up -d
   ```

3. Comprobar que el modelo y los servicios responden:
   - Configurador de tags: `http://localhost:9000/Tags.json`
   - Modelos cargados en `ml_template`: `http://localhost:5000/api/models`
   - Grafana: `http://localhost:3000` (importar `../grafana_dashboard_comparativa.json`)

## Archivos de ejemplo incluidos

- `params.json`: parámetros de ventana temporal (`n_steps: 10`).
- `output_tags.json`: variable objetivo (`3_TT075_Temperatura_Agua_Dispersión_Cáscara_ºC`).
