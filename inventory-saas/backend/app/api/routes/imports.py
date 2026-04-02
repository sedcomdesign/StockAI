from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.db.models import ImportRun, InventoryItem, CalcResult
from app.ingestion.excel import parse_details_sheet
from app.ingestion.mapping import normalize_row
from app.engine.options import compute_options_payload

router = APIRouter()

@router.post('/excel', response_model=dict)
def upload_excel(tenant_id: str, file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not file.filename.lower().endswith(('.xlsx', '.xlsm')):
        raise HTTPException(status_code=400, detail='Unsupported file type (use .xlsx or .xlsm)')

    content = file.file.read()
    rows = parse_details_sheet(content)
    if not rows:
        raise HTTPException(status_code=400, detail="No rows found in 'details' sheet")

    run = ImportRun(tenant_id=tenant_id, filename=file.filename)
    db.add(run)
    db.commit()
    db.refresh(run)

    items = []
    for r in rows:
        n = normalize_row(r)
        items.append(InventoryItem(
            import_id=run.id,
            sku=n['sku'],
            description=n.get('description',''),
            unit_cost=float(n.get('unit_cost') or 0),
            on_hand=float(n.get('on_hand') or 0),
            lead_time_days=float(n.get('lead_time_days') or 0),
            raw=r,
        ))

    db.add_all(items)
    db.commit()
    return {'import_id': run.id, 'rows': len(items)}

@router.post('/{import_id}/calculate', response_model=dict)
def calculate(import_id: str, config: dict | None = None, db: Session = Depends(get_db)):
    run = db.query(ImportRun).filter(ImportRun.id == import_id).first()
    if not run:
        raise HTTPException(status_code=404, detail='Import not found')

    items = db.query(InventoryItem).filter(InventoryItem.import_id == import_id).all()
    payload = compute_options_payload([i.raw for i in items], config or {})

    existing = db.query(CalcResult).filter(CalcResult.import_id == import_id).first()
    if existing:
        existing.payload = payload
    else:
        db.add(CalcResult(import_id=import_id, payload=payload))

    db.commit()
    return {'import_id': import_id, 'status': 'computed'}

@router.get('/{import_id}/results', response_model=dict)
def results(import_id: str, db: Session = Depends(get_db)):
    res = db.query(CalcResult).filter(CalcResult.import_id == import_id).first()
    if not res:
        raise HTTPException(status_code=404, detail='No results yet. Run /calculate')
    return res.payload
