from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

router = APIRouter(prefix="/pengguna", tags=["pengguna"])

DATA_PENGGUNA = []

class PenggunaIn(BaseModel):
    email: str
    password: str
class PenggunaOut(BaseModel):
    id: int
    email: str
    
@router.post("/pengguna", response_model=PenggunaOut,
          status_code=201)
def daftar(p: PenggunaIn):
    baru = {
        "id": len(DATA_PENGGUNA) + 1,
        **p.model_dump()
        }
    DATA_PENGGUNA.append(baru)
    return baru   