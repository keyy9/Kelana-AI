# KelanaAI

KelanaAI adalah aplikasi perencana perjalanan berbasis AI. Repositori ini merupakan hasil pengerjaan bertahap (sesi per sesi) dalam membangun fitur-fitur KelanaAI.

## Sesi 1 — Trip Summary Generator (Console App)

Fitur pertama yang dibangun adalah **Trip Summary Generator**, sebuah aplikasi konsol sederhana berbasis Python yang:

- Meminta input interaktif dari pengguna (destinasi, negara, jumlah hari, budget, mata uang, bulan keberangkatan).
- Melakukan validasi & konversi tipe data (`int()` untuk jumlah hari, `float()` untuk budget).
- Mencetak ringkasan perjalanan dalam format yang rapi menggunakan f-strings.

### Struktur Proyek

```
kelana-ai/
├── README.md
├── backend/
│   └── main.py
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
========================
       KelanaAI
========================
Destination : Osaka
Country     : Japan
Days        : 5
Budget      : 1500.00 USD
Currency    : USD
Travel Month: December
========================
```

## Roadmap

- [x] Sesi 1: Trip Summary Generator (console app)
- [ ] Sesi 2: (menyusul)
