import re

from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from database import db
from models.models import User, Incident, AuditLog, IncidentNote, Notification
from extensions import bcrypt


auth = Blueprint("auth", __name__)



@auth.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        fullname = request.form["fullname"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        if password != confirm_password:

             return render_template(
                "register.html",
                error="Passwords do not match"
            )

        if len(password) < 8:

            return render_template(
               "register.html",
               error="Password must be at least 8 characters"
            )


        if not re.search("[A-Z]", password):

            return render_template(
               "register.html",
               error="Password must contain an uppercase letter"
            )


        if not re.search("[a-z]", password):

            return render_template(
               "register.html",
               error="Password must contain a lowercase letter"
            )


        if not re.search("[0-9]", password):

            return render_template(
                "register.html",
                error="Password must contain a number"
            )


        if not re.search("[@$!%*?&]", password):

            return render_template(
               "register.html",
               error="Password must contain a special character"
            )

        existing_user = User.query.filter_by(
            email=email
        ).first()

        if existing_user:

            flash("Email already exists", "danger")

            return redirect(
                url_for("auth.register")
            )


        hashed_password = bcrypt.generate_password_hash(
            password
        ).decode("utf-8")


        new_user = User(
           fullname=fullname,
           email=email,
           password_hash=hashed_password,
           role="User"
        )

        db.session.add(new_user)

        db.session.commit()


        return redirect(
            url_for("auth.login")
        )


    return render_template("register.html")




@auth.route("/login", methods=["GET", "POST"])
def login():

     if request.method == "GET":
        session.clear()


     if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(
            email=email
        ).first()


        if user and bcrypt.check_password_hash(
            user.password_hash,
            password
        ):

            session["user_id"] = user.id
            session["username"] = user.fullname
            session["role"] = user.role

            print("LOGIN ROLE:", user.role)

            log = AuditLog(
             user_id=user.id,
             action="User logged in"
            )

            db.session.add(log)
            db.session.commit()

            if user.role.strip().lower() == "admin":

                return redirect(
                  url_for("auth.admin")
                )

            else:
                return redirect(
                url_for("auth.dashboard")
            )    


        flash("Invalid email or password", "danger")


     return render_template("login.html")



@auth.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(
            url_for("auth.login")
        )


    incidents = Incident.query.filter_by(
        user_id=session["user_id"]
    ).all()


    open_incidents = Incident.query.filter_by(
        user_id=session["user_id"],
        status="Open"
    ).count()


    resolved_incidents = Incident.query.filter_by(
        user_id=session["user_id"],
        status="Resolved"
    ).count()

    notifications = Notification.query.filter_by(
        user_id=session["user_id"]
    ).order_by(
        Notification.created_at.desc()
    ).limit(5).all()

    unread_notifications = Notification.query.filter_by(
        user_id=session["user_id"],
        is_read=False
    ).count()


    return render_template(
        "dashboard.html",
        incidents=incidents,
        open_incidents=open_incidents,
        resolved_incidents=resolved_incidents,
        notifications=notifications,
        unread_notifications=unread_notifications
    )    



@auth.route("/my-incidents")
def my_incidents():

    if "user_id" not in session:
        return redirect(
            url_for("auth.login")
        )

    incidents = Incident.query.filter_by(
      user_id=session["user_id"],
      deleted_by_user=False
    ).all()



    return render_template(
        "my_incidents.html",
        incidents=incidents
    )

@auth.route("/incident/<int:id>")
def incident_details(id):

    if "user_id" not in session:
        return redirect(
            url_for("auth.login")
        )


    incident = Incident.query.get_or_404(id)


    if incident.user_id != session["user_id"]:

        return "Access Denied", 403


    return render_template(
        "incident_details.html",
        incident=incident
    )

@auth.route("/admin")
def admin():

    if "user_id" not in session:
        return redirect(
            url_for("auth.login")
        )


    if session.get("role","").lower() != "admin":
        return "Access Denied", 403


    incidents = Incident.query.all()

    logs = AuditLog.query.order_by(
        AuditLog.timestamp.desc()
    ).limit(10).all()


    total_incidents = Incident.query.count()

    open_incidents = Incident.query.filter_by(

        status="Open"
    ).count()


    resolved_incidents = Incident.query.filter_by(
        status="Resolved"
    ).count()

    investigating_incidents = Incident.query.filter_by(
        status="Investigating"
    ).count()

    total_users = User.query.count()
    critical_incidents = Incident.query.filter_by(
        severity="Critical"
    ).count()


    high_incidents = Incident.query.filter_by(
        severity="High"
    ).count()


    medium_incidents = Incident.query.filter_by(
        severity="Medium"
    ).count()


    low_incidents = Incident.query.filter_by(
        severity="Low"
    ).count()

    return render_template(
        "admin.html",
        incidents=incidents,
        logs=logs,
        total_incidents=total_incidents,
        open_incidents=open_incidents,
        resolved_incidents=resolved_incidents,
        total_users=total_users,
        critical_incidents=critical_incidents,
        high_incidents=high_incidents,
        medium_incidents=medium_incidents,
        low_incidents=low_incidents,
        investigating_incidents=investigating_incidents
    )

@auth.route("/admin/incident/<int:id>")
def admin_incident_details(id):

    if "user_id" not in session:
        return redirect(
            url_for("auth.login")
        )


    if session.get("role","").lower() != "admin":
        return "Access Denied",403


    incident = Incident.query.get_or_404(id)


    notes = IncidentNote.query.filter_by(
        incident_id=id
    ).order_by(
        IncidentNote.created_at.desc()
    ).all()


    return render_template(
        "admin_incident_details.html",
        incident=incident,
        notes=notes
    )

@auth.route("/admin/incident/<int:id>/status", methods=["POST"])
def update_incident_status(id):

    if "user_id" not in session:
        return redirect(
            url_for("auth.login")
        )


    if session.get("role","").lower() != "admin":
        return "Access Denied", 403


    incident = Incident.query.get_or_404(id)

    new_status = request.form["status"]

    old_status = incident.status

    incident.status = new_status

    notification = Notification(
        user_id=incident.user_id,
        message=f"Your incident '{incident.title}' status changed from {old_status} to {new_status}"
    )


    log = AuditLog(
        user_id=session["user_id"],
        action=f"Updated incident {incident.id} status from {old_status} to {new_status}"
    )

    db.session.add(notification)

    db.session.add(log)

    db.session.commit()


    return redirect(
        url_for("auth.admin")
    )   

@auth.route("/incident/<int:id>/delete", methods=["POST"])
def delete_incident(id):

    if "user_id" not in session:
        return redirect(
            url_for("auth.login")
        )


    incident = Incident.query.get_or_404(id)


    if incident.user_id != session["user_id"]:
        return "Access Denied",403


    incident.deleted_by_user = True


    log = AuditLog(
        user_id=session["user_id"],
        action=f"User deleted incident {incident.id}"
    )


    db.session.add(log)

    db.session.commit()


    flash(
        "Incident removed from your dashboard",
        "success"
    )


    return redirect(
        url_for("auth.my_incidents")
    )

@auth.route("/admin/logs")
def audit_logs():

    if "user_id" not in session:
        return redirect(
            url_for("auth.login")
        )


    if session.get("role","").lower() != "admin":
        return "Access Denied", 403


    logs = AuditLog.query.order_by(
        AuditLog.timestamp.desc()
    ).all()


    return render_template(
        "audit_logs.html",
        logs=logs
    )

@auth.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():

    if request.method == "POST":

        email = request.form["email"]

        user = User.query.filter_by(
            email=email
        ).first()


        if not user:

            flash("Email address not found")

            return redirect(
                url_for("auth.forgot_password")
            )


        session["reset_user_id"] = user.id


        return redirect(
            url_for("auth.reset_password")
        )


    return render_template(
        "forgot_password.html"
    )

@auth.route("/reset-password", methods=["GET", "POST"])
def reset_password():

    if "reset_user_id" not in session:

        return redirect(
            url_for("auth.login")
        )


    if request.method == "POST":

        password = request.form["password"]
        confirm_password = request.form["confirm_password"]


        if password != confirm_password:

           return render_template(
               "reset_password.html",
               error="Passwords do not match"
            )


        hashed_password = bcrypt.generate_password_hash(
            password
        ).decode("utf-8")


        user = User.query.get(
            session["reset_user_id"]
        )


        user.password_hash = hashed_password


        log = AuditLog(
           user_id=user.id,
           action="User changed password"
        )


        db.session.add(log)

        db.session.commit()


        session.pop(
            "reset_user_id"
        )


        flash(
            "Password updated successfully","success"
        )


        return redirect(
            url_for("auth.login")
        )


    return render_template(
        "reset_password.html"
    )

@auth.route("/profile")
def profile():

    if "user_id" not in session:

        return redirect(
            url_for("auth.login")
        )

    user = User.query.get_or_404(
        session["user_id"]
    )

    return render_template(
        "profile.html",
        user=user
    )

@auth.route("/logout")
def logout():

    session.clear()

    return redirect(
        url_for("auth.login")
    )


@auth.route("/profile/edit", methods=["GET", "POST"])
def edit_profile():

    if "user_id" not in session:
        return redirect(
            url_for("auth.login")
        )


    user = User.query.get_or_404(
        session["user_id"]
    )


    if request.method == "POST":

        fullname = request.form["fullname"]
        email = request.form["email"]


        existing_user = User.query.filter(
            User.email == email,
            User.id != user.id
        ).first()


        if existing_user:

            flash(
                "Email already in use",
                "danger"
            )

            return redirect(
                url_for("auth.edit_profile")
            )


        user.fullname = fullname
        user.email = email


        db.session.commit()


        log = AuditLog(
            user_id=user.id,
            action="User updated profile information"
        )


        db.session.add(log)
        db.session.commit()


        session["username"] = user.fullname


        flash(
            "Profile updated successfully",
            "success"
        )


        return redirect(
            url_for("auth.profile")
        )


    return render_template(
        "edit_profile.html",
        user=user
    )

@auth.route("/profile/change-password", methods=["GET", "POST"])
def change_password():

    if "user_id" not in session:
        return redirect(
            url_for("auth.login")
        )


    user = User.query.get_or_404(
        session["user_id"]
    )


    if request.method == "POST":

        current_password = request.form["current_password"]
        new_password = request.form["new_password"]
        confirm_password = request.form["confirm_password"]


        if not bcrypt.check_password_hash(
            user.password_hash,
            current_password
        ):

            return render_template(
                "change_password.html",
                error="Current password is incorrect"
            )


        if new_password != confirm_password:

            return render_template(
                "change_password.html",
                error="Passwords do not match"
            )


        user.password_hash = bcrypt.generate_password_hash(
            new_password
        ).decode("utf-8")


        db.session.commit()


        log = AuditLog(
            user_id=user.id,
            action="User changed password from profile settings"
        )


        db.session.add(log)

        db.session.commit()


        flash(
            "Password changed successfully",
            "success"
        )


        return redirect(
            url_for("auth.profile")
        )


    return render_template(
        "change_password.html"
    )

@auth.route("/admin/incident/<int:id>/note", methods=["POST"])
def add_incident_note(id):

    if "user_id" not in session:
        return redirect(
            url_for("auth.login")
        )


    if session.get("role").lower() != "admin":
        return "Access Denied", 403


    incident = Incident.query.get_or_404(id)


    note_text = request.form.get("note")


    note = IncidentNote(
        incident_id=incident.id,
        admin_id=session["user_id"],
        note=note_text
    )


    db.session.add(note)


    log = AuditLog(
        user_id=session["user_id"],
        action=f"Added investigation note to incident {incident.id}"
    )


    db.session.add(log)

    db.session.commit()


    flash(
        "Investigation note added successfully",
        "success"
    )


    return redirect(
        url_for(
            "auth.admin_incident_details",
            id=id
        )
    )


    