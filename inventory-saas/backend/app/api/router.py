from fastapi import APIRouter
from app.api.routes import tenants, imports

api_router = APIRouter()
api_router.include_router(tenants.router, prefix='/tenants', tags=['tenants'])
api_router.include_router(imports.router, prefix='/imports', tags=['imports'])
