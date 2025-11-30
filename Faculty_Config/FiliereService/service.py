from models import Filiere, db

class FiliereService:

    def add(self, data):
        f = Filiere(**data)
        db.session.add(f)
        db.session.commit()
        return f

    def get_all(self):
        return Filiere.query.all()

    def get_by_id(self, id):
        return Filiere.query.get_or_404(id)

    def delete(self, id):
        f = Filiere.query.get_or_404(id)
        db.session.delete(f)
        db.session.commit()

    def update(self, id, data):
        f = Filiere.query.get_or_404(id)
        if "code" in data:
            f.code = data["code"]
        if "libelle" in data:
            f.libelle = data["libelle"]
        db.session.commit()
        return f
