# Stock courant par article : derive des mouvements (vue v_stock_article), lecture seule.
# Completes les stocks par service (table stock_consommable) : ici le total est calcule, jamais saisi.
from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from crud_api.core.database import get_db
from crud_api.models import StockArticle

router = APIRouter()


@router.get("/stocks-courants")
async def stocks_courants(db: AsyncSession = Depends(get_db)):
    """Somme des entrees moins somme des sorties, par article ; `sous_seuil` compare au seuil d'alerte."""
    stmt = select(StockArticle).order_by(StockArticle.actif.desc(), StockArticle.designation)
    rows = (await db.scalars(stmt)).all()
    return [
        {
            "article_id": r.article_id, "reference": r.reference, "designation": r.designation,
            "categorie": r.categorie, "unite": r.unite, "seuil_alerte": r.seuil_alerte,
            "actif": r.actif, "stock": r.stock, "sous_seuil": r.sous_seuil,
        }
        for r in rows
    ]
