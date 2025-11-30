from flask import (Blueprint, request, jsonify)
from service import FiliereService

routes = Blueprint("routes", __name__)
service = FiliereService()

@routes.route("/v1/filieres/<int:id>", methods=["GET"])
def get_by_id(id):
    f = service.get_by_id(id)
    return jsonify({
        "idFiliere": f.idFiliere,   # hna smiya sahih
        "code": f.code,
        "libelle": f.libelle
    })
