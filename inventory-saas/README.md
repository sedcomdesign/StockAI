# Inventory SaaS (Phase 2) — MVP exécutable

Plateforme web (SaaS-ready) pour remplacer ton outil Excel/VBA :
- Import du fichier Excel (onglet **details**, colonnes **A→AH**)
- Calculs de gestion de stock (ABC, couverture, min/max/ROP) dans un moteur Python
- Tableaux + datasets de graphiques (Pareto, couverture)
- Stockage PostgreSQL

> Note importante : je n’ai pas accès ici au code VBA de ton fichier (il n’a pas été retrouvé via la recherche M365). Ce repo contient un moteur complet et extensible, avec des points d’extension pour coller la logique VBA 1:1 quand tu fournis les modules exportés (.bas) ou un fichier .xlsm uploadable.

## Lancer en local (Docker)
```bash
cp .env.example .env
docker compose up --build
```
Frontend: http://localhost:5173
Backend (Swagger): http://localhost:8000/docs

## API
- POST /api/tenants
- GET /api/tenants
- POST /api/imports/excel?tenant_id=...
- POST /api/imports/{import_id}/calculate
- GET /api/imports/{import_id}/results

## Mapping colonnes A→AH
Adapter `backend/app/ingestion/mapping.py` selon tes en-têtes réels.
