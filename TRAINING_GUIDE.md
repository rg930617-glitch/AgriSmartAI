
# AI model training guide

A pretrained PlantVillage MobileNetV2 model is integrated and downloads automatically on the first scan. This guide is only for replacing it with a custom model trained on your own labeled dataset. Download a properly licensed labeled crop-leaf dataset and organize it like:
```
dataset/train/Tomato___Early_blight/*.jpg
dataset/train/Tomato___healthy/*.jpg
dataset/validation/Tomato___Early_blight/*.jpg
dataset/validation/Tomato___healthy/*.jpg
```
Use matching class folders for training and validation and reserve a separate untouched test set. Install a TensorFlow version compatible with your OS/Python and then run:
```
pip install tensorflow
python train_model.py --data dataset --epochs 15
```
The custom training script writes separate files (`custom_crop_disease_model.keras` and `custom_class_names.json`) so it does not overwrite the integrated pretrained model. A separate predictor change is required before switching the app to that custom model. Do not use model predictions for farm treatment until the model has been tested on local field images and recommendations reviewed by an agricultural expert. Confidence is not a guarantee of correctness.
