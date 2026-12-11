# MobileNetV2 model details

## Model provenance

- Architecture: MobileNetV2 fine-tuned for PlantVillage leaf classification.
- Upstream repository: https://github.com/codebyash-21/MobileNetV2-trained-on-PlantVillage
- Hosted Keras weights: https://huggingface.co/ashikaasriarun/MobileNet-V2-PlantVillage
- Upstream-reported input: 160 × 160 RGB.
- Upstream-reported validation accuracy: 99.36% (repository claim; not independently reproduced in this project).
- License stated by upstream repository/model page: MIT.
- The app preprocesses RGB images with TensorFlow MobileNetV2 `preprocess_input` and checks the 38-output/38-label match at load time.

## Supported crops and classes

The following list is taken from the upstream `labels_pv_original.json` file and copied in the same order to `app/models/class_names.json`.

### Apple
- Apple scab
- Black rot
- Cedar apple rust
- healthy

### Blueberry
- healthy

### Cherry
- Powdery mildew
- healthy

### Corn
- Cercospora leaf spot Gray leaf spot
- Common rust 
- Northern Leaf Blight
- healthy

### Grape
- Black rot
- Esca (Black Measles)
- Leaf blight (Isariopsis Leaf Spot)
- healthy

### Orange
- Haunglongbing (Citrus greening)

### Peach
- Bacterial spot
- healthy

### Bell Pepper
- Bacterial spot
- healthy

### Potato
- Early blight
- Late blight
- healthy

### Raspberry
- healthy

### Soybean
- healthy

### Squash
- Powdery mildew

### Strawberry
- Leaf scorch
- healthy

### Tomato
- Bacterial spot
- Early blight
- Late blight
- Leaf Mold
- Septoria leaf spot
- Spider mites Two-spotted spider mite
- Target Spot
- Tomato Yellow Leaf Curl Virus
- Tomato mosaic virus
- healthy

## Important limitations

- The model is trained on PlantVillage images. Its reported validation score should not be interpreted as proven accuracy on photographs taken in real fields.
- The app supports only the 14 crops and 38 classes listed above. Crops outside this list are not classified.
- If the predicted crop prefix differs from the crop selected by the farmer, the app abstains and returns an uncertain result.
- Low-confidence results return `Uncertain`; the threshold can be adjusted with `CONFIDENCE_THRESHOLD` after appropriate validation.
- Do not use the output alone to decide pesticide or treatment use. Confirm with a qualified local agricultural expert.
- Model weights are downloaded on first scan because the execution environment used to prepare this ZIP could not retrieve the binary artifact. Internet access is required for the first scan; after a successful download the weights are cached at `app/models/crop_disease_model.keras`.
