# KelanaAI

KelanaAI adalah aplikasi perencana perjalanan berbasis AI. Repositori ini merupakan hasil pengerjaan bertahap (sesi per sesi) dalam membangun fitur-fitur KelanaAI.

## Sesi 1 — Trip Summary Generator (Console App)

Fitur pertama yang dibangun adalah **Trip Summary Generator**, sebuah aplikasi konsol sederhana berbasis Python yang:

- Meminta input interaktif dari pengguna (destinasi, negara, jumlah hari, budget, mata uang, bulan keberangkatan).
- Melakukan validasi & konversi tipe data (`int()` untuk jumlah hari, `float()` untuk budget).
- Mencetak ringkasan perjalanan dalam format yang rapi menggunakan f-strings.

## Sesi 2 — Recommendation Engine (Layered Architecture)

Fitur kedua yang dibangun adalah **Recommendation Engine**, dengan pemisahan business logic ke dalam layer tersendiri:

- `backend/services/trip_service.py` — business logic layer:
  - `get_trip_category(budget)` — menentukan kategori (`Backpacker` / `Standard` / `Luxury`) berdasarkan budget.
  - `get_travel_season(month)` — menentukan musim (`Peak Season` / `Holiday Season` / `Regular Season`) berdasarkan bulan.
  - `calculate_daily_budget(budget, days)` — menghitung anggaran harian.
  - `get_recommended_places(destination)` — mengembalikan `list` tempat rekomendasi berdasarkan destinasi.
- `backend/main.py` — presentation layer: menangani input/output pengguna dan memanggil fungsi dari `services.trip_service`.

### Struktur Proyek

```
kelana-ai/
├── README.md
├── backend/
│   ├── main.py
│   └── services/
│       ├── __init__.py
│       └── trip_service.py
└── frontend/
    └── .gitkeep
```

### Cara Menjalankan

```bash
cd backend
python main.py
```

### Contoh Output

```
==================================
             KelanaAI
==================================
Destination : Japan
Days        : 5
Budget      : 1500 USD
Category    : Standard
Daily Budget: 300 USD/Day
Travel Month: December
Season      : Peak Season

Recommended Places
- Tokyo Tower
- Shibuya
- Mount Fuji
```

## Sesi 3 — REST API dengan FastAPI

Pada sesi ini, KelanaAI mulai "berkomunikasi" lewat web dengan REST API menggunakan **FastAPI**. Business logic di `services/trip_service.py` tidak diubah — hanya diekspos lewat endpoint HTTP baru.

- `backend/main.py` sekarang berisi **FastAPI app** (`app = FastAPI()`), bukan lagi console app.
- Console app dari Sesi 1 & 2 tetap tersedia di `backend/console_app.py` untuk dijalankan manual bila diperlukan.
- Dua endpoint GET baru ditambahkan:

| Method | Endpoint | Contoh Response |
|--------|----------|------------------|
| GET | `/api/v1/recommendations` | `["Tokyo Tower", "Mount Fuji", "Shibuya"]` |
| GET | `/api/v1/transportations` | `["Bus", "Train", "Flight"]` |

### Struktur Proyek

```
kelana-ai/
├── README.md
├── backend/
│   ├── main.py            # FastAPI app (web service)
│   ├── console_app.py     # console app (Sesi 1 & 2)
│   ├── requirements.txt
│   └── services/
│       ├── __init__.py
│       └── trip_service.py
└── frontend/
    └── .gitkeep
```

### Cara Menjalankan API

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

Lalu buka Swagger UI di [http://localhost:8000/docs](http://localhost:8000/docs) untuk mencoba endpoint secara interaktif.

### Cara Menjalankan Console App (opsional)

```bash
cd backend
python console_app.py
```

## Roadmap

- [x] Sesi 1: Trip Summary Generator (console app)
- [x] Sesi 2: Recommendation Engine (layered architecture)
- [x] Sesi 3: REST API dengan FastAPI
- [ ] Sesi 4: (menyusul)
