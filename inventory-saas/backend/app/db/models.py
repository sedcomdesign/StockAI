import uuid
from datetime import datetime
from sqlalchemy import String, DateTime, ForeignKey, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base

class Tenant(Base):
    __tablename__ = 'tenants'
    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String, unique=True, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    imports: Mapped[list['ImportRun']] = relationship(back_populates='tenant')

class ImportRun(Base):
    __tablename__ = 'imports'
    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    tenant_id: Mapped[str] = mapped_column(String, ForeignKey('tenants.id'), index=True)
    filename: Mapped[str] = mapped_column(String)
    uploaded_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    tenant: Mapped['Tenant'] = relationship(back_populates='imports')
    items: Mapped[list['InventoryItem']] = relationship(back_populates='import_run', cascade='all, delete-orphan')
    result: Mapped['CalcResult'] = relationship(back_populates='import_run', uselist=False, cascade='all, delete-orphan')

class InventoryItem(Base):
    __tablename__ = 'inventory_items'
    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    import_id: Mapped[str] = mapped_column(String, ForeignKey('imports.id'), index=True)
    sku: Mapped[str] = mapped_column(String, index=True)
    description: Mapped[str] = mapped_column(String, default='')
    unit_cost: Mapped[float] = mapped_column(default=0.0)
    on_hand: Mapped[float] = mapped_column(default=0.0)
    lead_time_days: Mapped[float] = mapped_column(default=0.0)
    raw: Mapped[dict] = mapped_column(JSON, default=dict)
    import_run: Mapped['ImportRun'] = relationship(back_populates='items')

class CalcResult(Base):
    __tablename__ = 'calc_results'
    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    import_id: Mapped[str] = mapped_column(String, ForeignKey('imports.id'), unique=True)
    computed_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    payload: Mapped[dict] = mapped_column(JSON, default=dict)
    import_run: Mapped['ImportRun'] = relationship(back_populates='result')
