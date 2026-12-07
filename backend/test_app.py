from fastapi.testclient import TestClient
from main import app, ClinicalRecord

client = TestClient(app)


def test_clinical_record_model_unit():
    record = ClinicalRecord(
        animal_name="Luna (Cachorra)",
        diagnosis="Check-up geral",
        medication="Vermífugo",
        stock_status="Estoque Regular",
    )
    assert record.animal_name == "Luna (Cachorra)"
    assert record.stock_status == "Estoque Regular"


def test_read_root_integration():
    response = client.get("/")
    assert response.status_code == 200
    assert "APASFA" in response.json()["message"]


def test_get_and_create_records_integration():
    get_resp = client.get("/records")
    assert get_resp.status_code == 200
    assert len(get_resp.json()) >= 2

    new_record = {
        "animal_name": "Bidu (Cachorro)",
        "diagnosis": "Curativo em pata",
        "medication": "Pomada cicatrizante",
        "stock_status": "Estoque Baixo",
    }
    post_resp = client.post("/records", json=new_record)
    assert post_resp.status_code == 200
    assert post_resp.json()["animal_name"] == "Bidu (Cachorro)"
