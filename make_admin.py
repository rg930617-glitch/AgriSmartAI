
import sys
from app import create_app, db
from app.models import User
if len(sys.argv) != 2:
    raise SystemExit("Usage: python make_admin.py farmer-email@example.com")
app = create_app()
with app.app_context():
    user = User.query.filter_by(email=sys.argv[1].lower()).first()
    if not user: raise SystemExit("No account found for that email. Register first.")
    user.role = "admin"
    db.session.commit()
    print(f"{user.email} is now an admin.")
