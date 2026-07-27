from app import app
from models.models import AuditLog

with app.app_context():
    logs = AuditLog.query.all()

    for log in logs:
        print(log.action, log.timestamp)