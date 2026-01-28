from flask import Blueprint, render_template, request, current_app
import os
from werkzeug.utils import secure_filename

from app.mail_service import send_bulk_email

main = Blueprint("main", __name__)


@main.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        subject = request.form["subject"]
        body_template = request.form["body"]

        uploaded_files = request.files.getlist("attachments")

        saved_files = []

        # Save uploaded files
        for file in uploaded_files:
            if file.filename != "":
                filename = secure_filename(file.filename)

                filepath = os.path.join(
                    current_app.config["UPLOAD_FOLDER"],
                    filename
                )

                file.save(filepath)
                saved_files.append(filepath)

        # Send email with uploaded attachments
        send_bulk_email(subject, body_template, saved_files)

        return "✅ Emails Sent Successfully!"

    return render_template("index.html")
