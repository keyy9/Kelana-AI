"""
trip_service.py
Business logic layer untuk KelanaAI Recommendation Engine.
Berisi fungsi-fungsi murni (pure functions) yang tidak menangani input/output pengguna.
"""

# Daftar rekomendasi tempat per destinasi.
# Jika destinasi tidak ditemukan, akan digunakan daftar default.
RECOMMENDED_PLACES = {
    "japan": ["Tokyo Tower", "Mount Fuji", "Shibuya"],
    "indonesia": ["Bali Beach", "Borobudur Temple", "Mount Bromo"],
    "france": ["Eiffel Tower", "Louvre Museum", "Palace of Versailles"],
    "thailand": ["Grand Palace", "Phi Phi Islands", "Chiang Mai Old City"],
}

DEFAULT_PLACES = ["City Center", "Local Market", "Popular Landmark"]

# Daftar moda transportasi yang tersedia untuk direkomendasikan ke pengguna.
TRANSPORTATION_OPTIONS = ["Bus", "Train", "Flight"]


def get_trip_category(budget):
    """Menentukan kategori perjalanan berdasarkan besaran budget."""
    if budget < 1000:
        return "Backpacker"
    elif budget <= 3000:
        return "Standard"
    else:
        return "Luxury"


def get_travel_season(month):
    """Menentukan kategori musim perjalanan berdasarkan bulan."""
    normalized_month = month.strip().lower()

    if normalized_month == "december":
        return "Peak Season"
    elif normalized_month == "june":
        return "Holiday Season"
    else:
        return "Regular Season"


def calculate_daily_budget(budget, days):
    """Menghitung anggaran harian dengan membagi total budget dengan jumlah hari."""
    if days <= 0:
        return 0
    return budget / days


def get_recommended_places(destination):
    """
    Mengembalikan daftar (list) tempat rekomendasi berdasarkan destinasi.
    Menggunakan loop for untuk membangun list hasil (misalnya jika ingin
    menambahkan pemrosesan tambahan per item, seperti kapitalisasi).
    """
    key = destination.strip().lower()
    raw_places = RECOMMENDED_PLACES.get(key, DEFAULT_PLACES)

    places = []
    for place in raw_places:
        places.append(place)

    return places


def get_transportation_options():
    """
    Mengembalikan daftar (list) moda transportasi yang tersedia.
    Menggunakan loop for untuk membangun list hasil.
    """
    options = []
    for option in TRANSPORTATION_OPTIONS:
        options.append(option)

    return options
