# Historique de maintenance : une ligne par intervention sur un materiel
from datetime import date, datetime

from pydantic import BaseModel

from crud_api.schemas.common import ORMModel, OptDate, OptS, OptText, S, partial


class MaintenanceCreate(BaseModel):
    materiel_id: int
    date_intervention: OptDate = None  # defaut : aujourd'hui
    changement: S(180)  # composant ou operation : « Changement de RAM »
    valeur: OptS(100) = None  # valeur apres changement : « 16 Go »
    commentaire: OptText = None
    effectue_par: int | None = None  # intervenant (defaut : utilisateur connecte)


MaintenanceUpdate = partial(MaintenanceCreate, "MaintenanceUpdate")


class MaintenanceOut(ORMModel):
    id: int
    materiel_id: int
    date_intervention: date
    changement: str
    valeur: str | None
    commentaire: str | None
    effectue_par: int | None
    cree_le: datetime
