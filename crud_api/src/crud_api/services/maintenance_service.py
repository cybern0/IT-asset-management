# Historique de maintenance des materiels : une ligne par intervention (composant change, valeur apres changement).
# Chaque creation alimente le journal d'audit (version limitee) et apparait dans le parcours du materiel.
from datetime import date
from typing import Any

from sqlalchemy.ext.asyncio import AsyncSession

from crud_api.core.errors import UnprocessableError
from crud_api.models import MaintenanceMateriel, Materiel
from crud_api.services import audit_service
from crud_api.services.base import CRUDService


class MaintenanceService(CRUDService[MaintenanceMateriel]):
    model = MaintenanceMateriel
    label = "Maintenance"

    async def prepare_create(self, db: AsyncSession, values: dict[str, Any]) -> dict[str, Any]:
        materiel = await db.get(Materiel, values["materiel_id"])
        if materiel is None:
            raise UnprocessableError("Matériel introuvable.", field="materiel_id")
        if values.get("date_intervention") is None:
            values["date_intervention"] = date.today()
        if values.get("effectue_par") is None:
            values["effectue_par"] = db.info.get("actor_id")
        return values

    async def after_create(self, db: AsyncSession, obj: MaintenanceMateriel) -> None:
        await audit_service.record(
            db, "MAINTENANCE_CREEE", "maintenance_materiel", obj.id,
            {"materiel_id": obj.materiel_id, "changement": obj.changement, "valeur": obj.valeur},
        )


maintenance_service = MaintenanceService()
