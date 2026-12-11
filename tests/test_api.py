import numpy as np
from fastapi.testclient import TestClient

from src.api import LICZBA_CECH, app
from src.wersja import WERSJA_API

# Testy nie uruchamiaja mechanizmu lifespan, bo TestClient jest tworzony bez
# konstrukcji with. Model uzyskuja przez podstawienie do app.state obiektu
# zastepczego, dzieki czemu nie potrzebuja dzialajacego serwera MLflow.


class ModelZastepczy:
    def __init__(self):
        self.liczba_wywolan = 0

    def predict(self, X):
        self.liczba_wywolan += 1
        return np.zeros(len(X), dtype=int)

    def predict_proba(self, X):
        return np.tile([0.9, 0.1], (len(X), 1))


klient = TestClient(app)
app.state.db_dsn = None


def test_health():
    app.state.model = ModelZastepczy()
    odpowiedz = klient.get("/health")
    assert odpowiedz.status_code == 200
    assert odpowiedz.json() == {"status": "ok", "model_zaladowany": True}


def test_wersja():
    odpowiedz = klient.get("/wersja")
    assert odpowiedz.status_code == 200
    assert odpowiedz.json() == {"wersja": WERSJA_API}


def test_cechy():
    odpowiedz = klient.get("/cechy")
    assert odpowiedz.status_code == 200
    assert odpowiedz.json() == {"liczba_cech": LICZBA_CECH}


def test_predict():
    app.state.model = ModelZastepczy()
    odpowiedz = klient.post("/predict", json={"cechy": [0.0] * LICZBA_CECH})
    assert odpowiedz.status_code == 200
    assert odpowiedz.json() == {"klasa": 0, "prawdopodobienstwo": 0.9}


def test_predict_niepoprawne_dane():
    app.state.model = ModelZastepczy()
    odpowiedz = klient.post("/predict", json={"cechy": [1.0, 2.0, 3.0]})
    assert odpowiedz.status_code == 422


def test_predict_batch():
    model = ModelZastepczy()
    app.state.model = model
    obserwacje = [{"cechy": [0.0] * LICZBA_CECH} for _ in range(3)]
    odpowiedz = klient.post("/predict-batch", json={"obserwacje": obserwacje})
    assert odpowiedz.status_code == 200
    assert len(odpowiedz.json()["predykcje"]) == 3
    assert model.liczba_wywolan == 1


def test_history_ujemny_limit():
    odpowiedz = klient.get("/history?limit=-1")
    assert odpowiedz.status_code == 422
