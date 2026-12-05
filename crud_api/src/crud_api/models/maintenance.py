# Historique de maintenance des materiels : ecrit par l'utilisateur (onglet Maintenances),
# lu par la fiche du materiel et la tracabilite (le parcours du materiel affiche chaque intervention).
from datetime import date, datetime

from sqlalchemy import BigInteger, Date, DateTime, ForeignKey, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from crud_api.core.database import Base
from crud_api.models._mixins import IdMixin


class MaintenanceMateriel(IdMixin, Base):
    __tablename__ = "maintenance_materiel"

    materiel_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("materiel.id"))
    date_intervention: Mapped[date] = mapped_column(Date, server_default=func.current_date())
    changement: Mapped[str] = mapped_column(String(180))  # composant ou operation : « Changement de RAM »
    valeur: Mapped[str | None] = mapped_column(String(100))  # valeur apres changement : « 16 Go »
    commentaire: Mapped[str | None] = mapped_column(Text)
    effectue_par: Mapped[int | None] = mapped_column(BigInteger, ForeignKey("utilisateur.id"))
    cree_le: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
