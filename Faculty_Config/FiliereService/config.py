import os

class Config:
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:@localhost:3306/filiere_db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JWT_ALGORITHM = "RS256"
    JWT_PUBLIC_KEY = open("keys/publicKey.pem", "r").read()
