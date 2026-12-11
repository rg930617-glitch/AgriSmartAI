
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from . import db
from .models import User, Scan
from .recommendations import get_advice
from .predictor import predict_image_with_details, SUPPORTED_CROPS
import uuid, os, json

main = Blueprint("main", __name__)
ALLOWED = {"jpg","jpeg","png","webp"}

@main.get("/")
def home():
    return render_template("home.html")

@main.get("/dashboard")
@login_required
def dashboard():
    scans = Scan.query.filter_by(user_id=current_user.id).order_by(Scan.created_at.desc()).limit(10).all()
    return render_template("dashboard.html", scans=scans)

@main.route("/scan", methods=["GET","POST"])
@login_required
def scan():
    result = None
    if request.method == "POST":
        f = request.files.get("image")
        crop = request.form.get("crop","").strip()
        ext = f.filename.rsplit(".",1)[-1].lower() if f and "." in f.filename else ""
        if not f or not f.filename or ext not in ALLOWED or not crop:
            flash("Choose a crop and a JPG, PNG or WEBP leaf photo.", "error")
            return redirect(url_for("main.scan"))
        filename = uuid.uuid4().hex + "_" + secure_filename(f.filename)
        dest = os.path.join(current_app.config["UPLOAD_FOLDER"], filename)
        f.save(dest)
        label, confidence, status, top5 = predict_image_with_details(dest, crop)
        advice = get_advice(label, crop) if status == "predicted" else get_advice("uncertain", crop)
        scan = Scan(user_id=current_user.id, crop=crop, image_path="uploads/"+filename,
                    predicted_class=label, confidence=confidence, status=status,
                    result_json=json.dumps(advice))
        db.session.add(scan); db.session.commit()
        result = {"label":label, "confidence":round(confidence*100,1), "status":status, "advice":advice, "top5":top5, "selected_crop":crop}
    return render_template("scan.html", result=result, supported_crops=list(SUPPORTED_CROPS.keys()))

@main.get("/admin")
@login_required
def admin():
    if current_user.role != "admin":
        flash("Admin access required.", "error")
        return redirect(url_for("main.dashboard"))
    farmers = User.query.filter_by(role="farmer").order_by(User.created_at.desc()).all()
    scans = Scan.query.order_by(Scan.created_at.desc()).limit(30).all()
    return render_template("admin.html", farmers=farmers, scans=scans)
