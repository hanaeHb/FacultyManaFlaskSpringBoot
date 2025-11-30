from models import Filiere
from Dto import RequestFiliereDTO, ResponseFiliereDTO


class FiliereMapper:

    @staticmethod
    def DTO_To_Entity(dto: RequestFiliereDTO) -> Filiere:
        """
        Convertit RequestFiliereDto -> Filiere (SQLAlchemy model)
        Si dto fields sont None, elles restent None (le service gère l'update).
        """
        # on ne commit pas ici, on retourne l'instance
        return Filiere(code=dto.code, libelle=dto.libelle)

    @staticmethod
    def Entity_To_DTO(entity: Filiere) -> ResponseFiliereDTO:
        """
        Convertit Filiere (model) -> ResponseFiliereDto
        """
        return ResponseFiliereDTO.from_model(entity)
