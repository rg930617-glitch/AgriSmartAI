
from datetime import datetime
from flask_login import UserMixin
from . import db

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    farmer_id = db.Column(db.String(24), unique=True, index=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(160), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    role = db.Column(db.String(16), default="farmer", nullable=False)
    language = db.Column(db.String(5), default="en")
    village = db.Column(db.String(100), default="")
    district = db.Column(db.String(100), default="")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    scans = db.relationship("Scan", backref="farmer", lazy=True)

class Scan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    crop = db.Column(db.String(80), nullable=False)
    image_path = db.Column(db.String(240), nullable=False)
    predicted_class = db.Column(db.String(120), default="Uncertain")
    confidence = db.Column(db.Float, default=0)
    status = db.Column(db.String(20), default="pending")
    result_json = db.Column(db.Text, default="{}")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
