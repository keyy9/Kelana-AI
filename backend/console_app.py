"""
KelanaAI - Trip Summary & Recommendation Engine
Sesi 2 (dipertahankan di Sesi 3): Presentation layer console (I/O) yang memanfaatkan business logic
di services/trip_service.py.
"""

from services.trip_service import (
    get_trip_category,
    get_travel_season,
    calculate_daily_budget,
    get_recommended_places,
)


def get_trip_input():
    """Meminta input interaktif dari pengguna dan melakukan konversi tipe data."""
    destination = input("Masukkan destinasi (contoh: Japan): ")
    country = input("Masukkan negara (contoh: Japan): ")

    while True:
        try:
            days = int(input("Masukkan jumlah hari perjalanan: "))
            break
        except ValueError:
            print("Input tidak valid. Jumlah hari harus berupa angka bulat (contoh: 5).")

    while True:
        try:
            budget = float(input("Masukkan total budget: "))
            break
        except ValueError:
            print("Input tidak valid. Budget harus berupa angka (contoh: 1500 atau 1500.50).")

    currency = input("Masukkan mata uang (contoh: USD): ")
    travel_month = input("Masukkan bulan keberangkatan (contoh: December): ")

    return destination, country, days, budget, currency, travel_month


def print_trip_summary(destination, country, days, budget, currency, travel_month):
    """Mencetak ringkasan perjalanan lengkap dengan rekomendasi berbasis logika bisnis."""
    category = get_trip_category(budget)
    season = get_travel_season(travel_month)
    daily_budget = calculate_daily_budget(budget, days)
    places = get_recommended_places(destination)

    print("\n==================================")
    print("             KelanaAI")
    print("==================================")
    print(f"Destination : {destination}")
    print(f"Days        : {days}")
    print(f"Budget      : {budget:.0f} {currency}")
    print(f"Category    : {category}")
    print(f"Daily Budget: {daily_budget:.0f} {currency}/Day")
    print(f"Travel Month: {travel_month}")
    print(f"Season      : {season}")

    print("\nRecommended Places")
    for place in places:
        print(f"- {place}")
    print()


def main():
    """Fungsi utama untuk menjalankan alur aplikasi KelanaAI."""
    print("Selamat datang di KelanaAI - Trip Summary Generator!\n")
    destination, country, days, budget, currency, travel_month = get_trip_input()
    print_trip_summary(destination, country, days, budget, currency, travel_month)


if __name__ == "__main__":
    main()
