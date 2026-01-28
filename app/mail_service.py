from flask_mail import Message
from jinja2 import Template

from app import mail
from app.models import User


def send_bulk_email(subject, body_template, attachment_paths):

    users = User.query.all()

    for user in users:
        print(user)

        # Dynamic Template Rendering
        template = Template(body_template)

        body = template.render(
            name=user.name,
            email=user.email
        )

        msg = Message(
            subject=subject,
            sender="yourmail@gmail.com",
            recipients=[user.email]
        )

        msg.body = body

        # Attach uploaded files
        for path in attachment_paths:
            filename = path.split("/")[-1]

            with open(path, "rb") as f:
                msg.attach(
                    filename,
                    "application/octet-stream",
                    f.read()
                )

        mail.send(msg)
