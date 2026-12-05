from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field


router = APIRouter(prefix="/matkul", tags=["matkul"])

DATA = [
    {"kode": "IF25-22014", "nama": "Pengembangan Aplikasi Web", "sks": 3},
    {"kode": "IF25-22017", "nama": "Pengembangan Aplikasi Mobile", "sks": 3},
    {"kode": "IF25-22099", "nama": "Kerja Praktik", "sks": 2},
]

class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)
    
class MatkulOut(MatkulIn):
    id: int

@router.get("")
def daftar(sks: int | None = None, batas: int = 14): #nim 124140009 -> 5 + A = 5+9=14
    hasil = [
        m for m in DATA
        if sks is None or m["sks"] == sks
    ]
    return hasil[:batas]

@router.get("/{kode}")
def detail(kode: str): 
    for m in DATA:
        if m["kode"] == kode:
            return m
        
    raise HTTPException(
            status_code=404,
            detail="Mata kuliah tidak ditemukan"
        )

@router.post("", response_model=MatkulOut,
          status_code=201)
def tambah(m: MatkulIn):
    for data in DATA:
        if data["kode"] == m.kode:
            raise HTTPException(
                status_code=409,
                detail="Kode mata kuliah sudah terdaftar"
            )
            
    baru = {
        "id": len(DATA) + 1, 
        **m.model_dump()
        }
    DATA.append(baru)
    return baru

@router.put("/{kode}", response_model=MatkulOut)
def ubah(kode: str, m: MatkulIn):
    for i, data in enumerate(DATA):
        if data["kode"] == kode:
            baru = {
                "id": data.get("id", i + 1),
                **m.model_dump()
            }
            DATA[i] = baru
            return baru
        
    raise HTTPException(
            status_code=404,
            detail="Mata Kuliah tidak di temukan"
            
        )
    
@router.delete("/{kode}", status_code=204)
def hapus(kode: str):
    for i, data in enumerate(DATA):
        if data["kode"] == kode:
            DATA.pop(i)
            return
    raise HTTPException(
        status_code=404,
        detail="Mata Kuliah tidak ditemukan"
    )