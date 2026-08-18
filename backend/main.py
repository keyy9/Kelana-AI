"""
KelanaAI - Trip Summary Generator
Sesi 1: Console App Sederhana untuk merangkum rencana perjalanan pengguna.
"""


def get_trip_input():
    """Meminta input interaktif dari pengguna dan melakukan konversi tipe data."""
    destination = input("Masukkan destinasi (contoh: Osaka): ")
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
    """Mencetak ringkasan perjalanan dengan format yang rapi menggunakan f-strings."""
    print("\n========================")
    print("       KelanaAI")
    print("========================")
    print(f"Destination : {destination}")
    print(f"Country     : {country}")
    print(f"Days        : {days}")
    print(f"Budget      : {budget:.2f} {currency}")
    print(f"Currency    : {currency}")
    print(f"Travel Month: {travel_month}")
    print("========================\n")


def main():
    """Fungsi utama untuk menjalankan alur aplikasi KelanaAI."""
    print("Selamat datang di KelanaAI - Trip Summary Generator!\n")
    destination, country, days, budget, currency, travel_month = get_trip_input()
    print_trip_summary(destination, country, days, budget, currency, travel_month)


if __name__ == "__main__":
    main()
