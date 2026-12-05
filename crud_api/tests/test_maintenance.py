"""Historique de maintenance : CRUD simple, alimente le journal d'audit et le parcours (testé dans test_tracabilite)."""
from tests.test_api import make_materiel, post


async def test_maintenance_crud_and_defaults(client):
    m = await make_materiel(client, "ORD-MNT", date_acquisition="2026-01-10")

    # creation avec defauts : date d'intervention = aujourd'hui, intervenant = utilisateur connecte
    row = await post(client, "/maintenances", {"materiel_id": m["id"], "changement": "Changement de RAM", "valeur": "16 Go"})
    assert row["materiel_id"] == m["id"] and row["changement"] == "Changement de RAM"
    assert row["valeur"] == "16 Go" and row["date_intervention"] is not None

    # modification puis suppression (historique corrigeable, contrairement aux mouvements de stock)
    rid = row["id"]
    r = await client.patch(f"/maintenances/{rid}", json={"valeur": "32 Go"})
    assert r.status_code == 200 and r.json()["valeur"] == "32 Go"
    r = await client.patch(f"/maintenances/{rid}", json={"changement": None})
    assert r.status_code == 422  # NOT NULL : le changement ne peut pas etre vide
    assert (await client.delete(f"/maintenances/{rid}")).status_code == 204

    rows = (await client.get("/maintenances")).json()
    assert all(x["id"] != rid for x in rows)


async def test_maintenance_rejects_unknown_materiel(client):
    r = await client.post("/maintenances", json={"materiel_id": 9999, "changement": "X"})
    assert r.status_code == 422 and r.json()["field"] == "materiel_id"
