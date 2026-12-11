"""PlantVillage MobileNetV2 inference for the AgriSmart AI college demo."""
import json, os, tempfile, urllib.request
from pathlib import Path

MODEL_DIR = Path(__file__).resolve().parent / "models"
MODEL_PATH = MODEL_DIR / "crop_disease_model.keras"
LABELS_PATH = MODEL_DIR / "class_names.json"
MODEL_URL = "https://huggingface.co/ashikaasriarun/MobileNet-V2-PlantVillage/resolve/main/best_mnv2_pv_original.keras"
IMAGE_SIZE = (160, 160)

SUPPORTED_CROPS = {
    "Apple": "Apple", "Blueberry": "Blueberry",
    "Cherry": "Cherry_(including_sour)", "Corn": "Corn_(maize)",
    "Grape": "Grape", "Orange": "Orange", "Peach": "Peach",
    "Bell Pepper": "Pepper,_bell", "Potato": "Potato",
    "Raspberry": "Raspberry", "Soybean": "Soybean",
    "Squash": "Squash", "Strawberry": "Strawberry", "Tomato": "Tomato",
}
MODEL, LABELS, LOAD_ERROR = None, [], None

def _download_model():
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix="mobilenetv2_", suffix=".download", dir=MODEL_DIR)
    os.close(fd)
    try:
        req = urllib.request.Request(MODEL_URL, headers={"User-Agent": "AgriSmart-AI/1.0"})
        with urllib.request.urlopen(req, timeout=120) as response, open(tmp, "wb") as target:
            while True:
                chunk = response.read(1024 * 1024)
                if not chunk: break
                target.write(chunk)
        if os.path.getsize(tmp) < 1_000_000:
            raise RuntimeError("Downloaded model file is unexpectedly small.")
        os.replace(tmp, MODEL_PATH)
    finally:
        if os.path.exists(tmp): os.remove(tmp)

def _load():
    global MODEL, LABELS, LOAD_ERROR
    if MODEL is not None: return True
    try:
        if not LABELS_PATH.exists():
            raise RuntimeError("Missing app/models/class_names.json")
        labels = json.loads(LABELS_PATH.read_text(encoding="utf-8"))
        if not isinstance(labels, list) or len(labels) != 38:
            raise RuntimeError("Expected 38 PlantVillage class labels.")
        if not MODEL_PATH.exists() or MODEL_PATH.stat().st_size < 1_000_000:
            _download_model()
        import tensorflow as tf
        model = tf.keras.models.load_model(str(MODEL_PATH), compile=False)
        if not model.output_shape or int(model.output_shape[-1]) != len(labels):
            raise RuntimeError("Model output count does not match class labels.")
        if tuple(model.input_shape[1:3]) != IMAGE_SIZE:
            raise RuntimeError(f"Unexpected model input shape: {model.input_shape}")
        MODEL, LABELS, LOAD_ERROR = model, labels, None
        print("MobileNetV2 model loaded successfully!")
        print("Total classes:", len(LABELS))
        return True
    except Exception as exc:
        LOAD_ERROR = str(exc)
        print("MODEL LOAD ERROR:", LOAD_ERROR)
        return False

def model_status():
    if MODEL is not None: return "loaded"
    if LOAD_ERROR: return "load_error"
    if MODEL_PATH.exists() and MODEL_PATH.stat().st_size > 1_000_000:
        return "downloaded_not_loaded"
    return "downloads_on_first_scan"

def _crop_prefix(name):
    return name.split("___", 1)[0] if "___" in name else ""

def _pretty_label(name):
    crop, _, disease = name.partition("___")
    crop = crop.replace("_(including_sour)", "").replace("_(maize)", "")
    crop = crop.replace("Pepper,_bell", "Bell Pepper").replace("_", " ").replace(",", "")
    return f"{crop} — {disease.replace('_', ' ').replace(',', '')}" if disease else name

def predict_image_with_details(path, selected_crop=None):
    """Return prediction plus top-5 model scores; never relabel a mismatched crop."""
    if not selected_crop or selected_crop not in SUPPORTED_CROPS:
        return "Uncertain — unsupported crop", 0.0, "unsupported_crop", []
    if not _load():
        return "Uncertain — model unavailable", 0.0, "model_unavailable", []
    try:
        import numpy as np
        import tensorflow as tf
        image = tf.keras.utils.load_img(path, target_size=IMAGE_SIZE, color_mode="rgb")
        array = tf.keras.utils.img_to_array(image).astype("float32")
        batch = tf.keras.applications.mobilenet_v2.preprocess_input(np.expand_dims(array, axis=0))
        scores = MODEL.predict(batch, verbose=0)[0]
        if len(scores) != len(LABELS) or not np.all(np.isfinite(scores)):
            return "Uncertain — invalid model output", 0.0, "uncertain", []
        order = np.argsort(scores)[::-1][:5]
        top5 = [{"label": _pretty_label(LABELS[int(i)]),
                 "raw_label": LABELS[int(i)],
                 "confidence": round(float(scores[int(i)]) * 100, 2),
                 "crop": _crop_prefix(LABELS[int(i)])} for i in order]
        best = int(order[0])
        confidence = float(scores[best])
        expected = SUPPORTED_CROPS[selected_crop]
        predicted_prefix = _crop_prefix(LABELS[best])
        if predicted_prefix != expected:
            return "Uncertain — crop does not match selected crop", confidence, "crop_mismatch", top5
        threshold = float(os.getenv("CONFIDENCE_THRESHOLD", "0.75"))
        if confidence < threshold:
            return "Uncertain — low confidence", confidence, "low_confidence", top5
        return _pretty_label(LABELS[best]), confidence, "predicted", top5
    except Exception as exc:
        print("PREDICTION ERROR:", repr(exc))
        return "Uncertain — prediction error", 0.0, "uncertain", []

def predict_image(path, selected_crop=None):
    label, confidence, status, _ = predict_image_with_details(path, selected_crop)
    return label, confidence, status
