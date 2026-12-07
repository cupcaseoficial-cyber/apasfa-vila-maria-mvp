from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="APASFA Gestão MVP", version="1.0.0")

class ClinicalRecord(BaseModel):
    id: Optional[int] = None
    animal_name: str
    diagnosis: str
    medication: str
    stock_status: str

db_records = [
    ClinicalRecord(id=1, animal_name="Mel (Cachorra)", diagnosis="Infecção leve de pele", medication="Antibiótico X", stock_status="Estoque Baixo"),
    ClinicalRecord(id=2, animal_name="Thor (Gato)", diagnosis="Vacinação V4 em dia", medication="Vacina Polivalente", stock_status="Estoque Regular")
]

@app.get("/")
def read_root():
    return {"message": "Bem-vindo à API do MVP da APASFA Vila Maria"}

@app.get("/records", response_model=List[ClinicalRecord])
def get_records():
    return db_records

@app.post("/records", response_model=ClinicalRecord)
def create_record(record: ClinicalRecord):
    record.id = len(db_records) + 1
    db_records.append(record)
    return record
