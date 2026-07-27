import os

class Config:
    SECRET_KEY = "cyberguard-secret-key"

    SQLALCHEMY_DATABASE_URI = "sqlite:///cyberguard.db"

    SQLALCHEMY_TRACK_MODIFICATIONS = False