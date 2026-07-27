from datetime import datetime
from database import db


class User(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    fullname = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    password_hash = db.Column(
        db.String(200),
        nullable=False
    )

    role = db.Column(
        db.String(20),
        default="User"
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    incidents = db.relationship(
        "Incident",
        backref="reporter",
        lazy=True
    )

    audit_logs = db.relationship(
       "AuditLog",
       backref="user",
       lazy=True
    )

    notes = db.relationship(
       "IncidentNote",
       foreign_keys="IncidentNote.admin_id",
       backref="admin",
       lazy=True
    )

    
class AuditLog(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )

    action = db.Column(
        db.String(200),
        nullable=False
    )

    timestamp = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )


class Recommendation(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    category = db.Column(
        db.String(100)
    )

    message = db.Column(
        db.Text
    )


class Incident(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )


    title = db.Column(
        db.String(100),
        nullable=False
    )


    category = db.Column(
        db.String(50),
        nullable=False
    )


    description = db.Column(
        db.Text,
        nullable=False
    )

    evidence = db.Column(
       db.String(255),
       nullable=True
    )

    severity = db.Column(
        db.String(20),
        default="Low"
    )


    status = db.Column(
        db.String(20),
        default="Open"
    )


    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id")
    )


    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    deleted_by_user = db.Column(
       db.Boolean,
       default=False
    )


class Notification(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )


    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )


    message = db.Column(
        db.Text,
        nullable=False
    )


    is_read = db.Column(
        db.Boolean,
        default=False
    )


    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )


User.notifications = db.relationship(
    "Notification",
    backref="user",
    lazy=True
)

class IncidentNote(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    incident_id = db.Column(
        db.Integer,
        db.ForeignKey("incident.id"),
        nullable=False
    )

    admin_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )

    note = db.Column(
        db.Text,
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )



Incident.notes = db.relationship(
    "IncidentNote",
    backref="incident",
    lazy=True
)


User.notes = db.relationship(
    "IncidentNote",
    backref="admin",
    lazy=True
)