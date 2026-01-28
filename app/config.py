import os
import urllib.parse
from dotenv import load_dotenv

load_dotenv()

class Config:

    # Database Config
    user = os.getenv("DB_USER")
    password = urllib.parse.quote(os.getenv("DB_PASSWORD"))
    host = os.getenv("DB_HOST")
    db_name = os.getenv("DB_NAME")

    SQLALCHEMY_DATABASE_URI = (
        f"mysql+pymysql://{user}:{password}@{host}/{db_name}"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Mail Config
    MAIL_SERVER = os.getenv("MAIL_SERVER")
    MAIL_PORT = 587
    MAIL_USE_TLS = True

    MAIL_USERNAME = os.getenv("MAIL_USERNAME")
    MAIL_PASSWORD = os.getenv("MAIL_PASSWORD")

    # Upload Folder Config
    UPLOAD_FOLDER = os.path.join("app", "uploads")
