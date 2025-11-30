from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
class Filiere(db.Model):
    __tablename__ = 'filiere'

    idFiliere = db.Column('idFiliere', db.Integer, primary_key=True)
    code = db.Column(db.String(50), nullable=False)
    libelle = db.Column(db.String(100), nullable=False)
