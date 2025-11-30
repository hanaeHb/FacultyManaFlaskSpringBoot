from dataclasses import dataclass

@dataclass
class ResponseFiliereDTO:
    idFiliere: int
    code: str
    libelle: str