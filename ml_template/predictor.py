import os
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["TF_NUM_INTRAOP_THREADS"] = "1"
os.environ["TF_NUM_INTEROP_THREADS"] = "1"

import json
import logging
import numpy as np
import joblib

import dtblock

logger = logging.getLogger("ml-template")

with open("/app/params.json", "r", encoding="utf-8") as f:
    _params = json.load(f)

N_STEPS = _params.get("n_steps", 30)

with open("/app/required_tags.json", "r", encoding="utf-8") as f:
    _required = json.load(f)

with open("/app/output_tags.json", "r", encoding="utf-8") as f:
    _outputs = json.load(f)

TAG_SALIDA_1 = list(_outputs.keys())[0]
VAR_ORDER = list(_required.keys())

MODEL_PATH         = os.getenv("MODEL_PATH",         "/app/models/modelo.h5")
SCALER_INPUT_PATH  = os.getenv("SCALER_INPUT_PATH",  "/app/models/scaler_input.pkl")
SCALER_OUTPUT_PATH = os.getenv("SCALER_OUTPUT_PATH", "/app/models/scaler_output.pkl")

model = None
scaler_input = None
scaler_output = None

if all(os.path.exists(p) for p in (MODEL_PATH, SCALER_INPUT_PATH, SCALER_OUTPUT_PATH)):
    logger.info(f"Cargando modelo desde {MODEL_PATH}...")
    import tensorflow as tf
    tf.config.threading.set_intra_op_parallelism_threads(1)
    tf.config.threading.set_inter_op_parallelism_threads(1)

    model         = tf.keras.models.load_model(MODEL_PATH, compile=False)
    scaler_input  = joblib.load(SCALER_INPUT_PATH)
    scaler_output = joblib.load(SCALER_OUTPUT_PATH)
    logger.info("✅ Modelo cargado.")
else:
    logger.warning(
        "⚠️ No se encontraron los archivos del modelo en /app/models/ "
        "(modelo.h5, scaler_input.pkl, scaler_output.pkl). "
        "Ejecutando en modo configuración/espera."
    )


def predict(data: dict) -> dict:
    """Ejecuta la predicción si el modelo está cargado; en caso contrario devuelve vacío."""
    if model is None or scaler_input is None or scaler_output is None:
        return {}

    histories = [data.get(var, [0.0] * N_STEPS) for var in VAR_ORDER]
    histories = [
        h if isinstance(h, list) else [float(h)] * N_STEPS
        for h in histories
    ]
    histories = [
        h[-N_STEPS:] if len(h) >= N_STEPS else [0.0] * (N_STEPS - len(h)) + h
        for h in histories
    ]

    window = [
        [histories[col][row] for col in range(len(VAR_ORDER))]
        for row in range(N_STEPS)
    ]

    X = np.array([scaler_input.transform(window)])
    y = scaler_output.inverse_transform(model.predict(X, verbose=0))[0][0]

    pred = round(float(y), 4)
    logger.info(f"Predicción {TAG_SALIDA_1}: {pred}")

    return {
        TAG_SALIDA_1: pred,
    }


if __name__ == "__main__":
    dtblock.run(predict)
