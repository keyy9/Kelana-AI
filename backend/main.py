"""
KelanaAI - REST API (FastAPI)
Sesi 3: Web service layer yang mengekspos business logic dari
services/trip_service.py sebagai endpoint REST API.

Jalankan dengan:
    uvicorn main:app --reload
"""

from fastapi import FastAPI

from services.trip_service import (
    get_recommended_places,
    get_transportation_options,
)

app = FastAPI(
    title="KelanaAI API",
    description="REST API untuk fitur Trip Summary & Recommendation Engine KelanaAI.",
    version="0.3.0",
)


@app.get("/")
def read_root():
    """Endpoint root sekadar untuk memastikan API berjalan."""
    return {"message": "Selamat datang di KelanaAI API!"}


@app.get("/api/v1/recommendations")
def get_recommendations():
    """
    Mengembalikan daftar rekomendasi tempat wisata.

    Response (contoh):
        ["Tokyo Tower", "Mount Fuji", "Shibuya"]
    """
    return get_recommended_places("japan")


@app.get("/api/v1/transportations")
def get_transportations():
    """
    Mengembalikan daftar pilihan moda transportasi.

    Response (contoh):
        ["Bus", "Train", "Flight"]
    """
    return get_transportation_options()
