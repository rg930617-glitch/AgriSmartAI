
from flask import Blueprint, jsonify, request
from flask_login import login_required, current_user
from .models import Scan, User
from . import db
from .predictor import model_status, SUPPORTED_CROPS

api = Blueprint("api", __name__)

@api.get("/health")
def health():
    return jsonify(status="ok", service="AgriSmart AI", ai_model=model_status(), supported_crops=list(SUPPORTED_CROPS.keys()), model_classes=38)

@api.get("/me")
@login_required
def me():
    return jsonify(farmer_id=current_user.farmer_id, name=current_user.name,
                   email=current_user.email, role=current_user.role, language=current_user.language)

@api.get("/scans")
@login_required
def scans():
    rows = Scan.query.filter_by(user_id=current_user.id).order_by(Scan.created_at.desc()).all()
    return jsonify([{"id":s.id,"crop":s.crop,"prediction":s.predicted_class,
                     "confidence":s.confidence,"status":s.status,
                     "created_at":s.created_at.isoformat()} for s in rows])

@api.get("/admin/farmers")
@login_required
def admin_farmers():
    if current_user.role != "admin": return jsonify(error="forbidden"), 403
    rows = User.query.filter_by(role="farmer").all()
    return jsonify([{"farmer_id":u.farmer_id,"name":u.name,"email":u.email} for u in rows])
