
"""Train MobileNetV2 from image folders. See TRAINING_GUIDE.md."""
import argparse, json
from pathlib import Path
import tensorflow as tf

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--data",default="dataset")
    ap.add_argument("--epochs",type=int,default=12)
    args=ap.parse_args()
    root=Path(args.data)
    tr=root/"train"; va=root/"validation"
    if not tr.exists() or not va.exists():
        raise SystemExit("Need dataset/train and dataset/validation class folders.")
    train=tf.keras.utils.image_dataset_from_directory(tr,image_size=(224,224),batch_size=32)
    val=tf.keras.utils.image_dataset_from_directory(va,image_size=(224,224),batch_size=32,shuffle=False)
    labels=train.class_names
    if labels != val.class_names: raise SystemExit("Train/validation classes must match.")
    aug=tf.keras.Sequential([tf.keras.layers.RandomFlip("horizontal"),tf.keras.layers.RandomRotation(.08),tf.keras.layers.RandomZoom(.1)])
    base=tf.keras.applications.MobileNetV2(include_top=False,weights="imagenet",input_shape=(224,224,3))
    base.trainable=False
    x=tf.keras.Input((224,224,3)); y=aug(x); y=tf.keras.applications.mobilenet_v2.preprocess_input(y); y=base(y,training=False)
    y=tf.keras.layers.GlobalAveragePooling2D()(y); y=tf.keras.layers.Dropout(.25)(y)
    out=tf.keras.layers.Dense(len(labels),activation="softmax")(y)
    model=tf.keras.Model(x,out)
    model.compile(optimizer="adam",loss="sparse_categorical_crossentropy",metrics=["accuracy"])
    model.fit(train,validation_data=val,epochs=args.epochs)
    base.trainable=True
    for layer in base.layers[:-30]: layer.trainable=False
    model.compile(optimizer=tf.keras.optimizers.Adam(1e-5),loss="sparse_categorical_crossentropy",metrics=["accuracy"])
    model.fit(train,validation_data=val,epochs=max(3,args.epochs//3))
    outdir=Path("app/models"); outdir.mkdir(parents=True,exist_ok=True)
    model.save(outdir/"custom_crop_disease_model.keras")
    (outdir/"custom_class_names.json").write_text(json.dumps(labels,indent=2),encoding="utf-8")
    print("Custom model saved separately. The integrated PlantVillage model and labels were not overwritten.")
    print("Evaluate on a separate field-image test set before switching the app to this custom model.")
if __name__=="__main__": main()
