from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db.models import Tenant

router = APIRouter()

class TenantCreate(BaseModel):
    name: str

@router.post('', response_model=dict)
def create_tenant(body: TenantCreate, db: Session = Depends(get_db)):
    t = Tenant(name=body.name)
    db.add(t)
    db.commit()
    db.refresh(t)
    return {'id': t.id, 'name': t.name}

@router.get('', response_model=list[dict])
def list_tenants(db: Session = Depends(get_db)):
    rows = db.query(Tenant).order_by(Tenant.created_at.desc()).all()
    return [{'id': r.id, 'name': r.name, 'created_at': r.created_at.isoformat()} for r in rows]
