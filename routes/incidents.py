from flask import Blueprint, render_template, request, redirect, url_for, session, current_app, flash
from database import db
from models.models import Incident, AuditLog

import os
from werkzeug.utils import secure_filename


incidents = Blueprint("incidents", __name__)


ALLOWED_EXTENSIONS = {
    "png",
    "jpg",
    "jpeg",
    "pdf",
    "txt",
    "log"
}


def allowed_file(filename):

    return "." in filename and \
        filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@incidents.route("/report", methods=["GET", "POST"])
def report_incident():

    if "user_id" not in session:

        return redirect(
            url_for("auth.login")
        )


    if request.method == "POST":

        title = request.form["title"]
        category = request.form["category"]
        description = request.form["description"]
        severity = request.form["severity"]


        evidence_filename = None


        file = request.files.get("evidence")


        if file and allowed_file(file.filename):

            filename = secure_filename(file.filename)

            upload_path = os.path.join(
                current_app.config["UPLOAD_FOLDER"],
                filename
            )


            file.save(upload_path)

            evidence_filename = filename



        new_incident = Incident(

            title=title,

            category=category,

            description=description,

            severity=severity,

            evidence=evidence_filename,

            user_id=session["user_id"]

        )


        db.session.add(new_incident)

        db.session.commit()


        log = AuditLog(
            user_id=session["user_id"],
            action="Created a new incident report"
        )

        db.session.add(log)

        db.session.commit()

        flash(
            "Incident reported successfully",
            "success"
        )

        return redirect(
            url_for("auth.dashboard")
        )


    return render_template(
        "report.html"
    )
