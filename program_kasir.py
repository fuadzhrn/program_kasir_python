# Program Kasir Sederhana - "Lancang Kuning Coffee"

MENU = {
    1: ("Kopi Susu", 15000),
    2: ("Espresso", 12000),
    3: ("Teh Tarik", 10000),
}

DISCOUNT_THRESHOLD = 50000   # minimal total kotor agar dapat diskon
DISCOUNT_RATE = 0.10         # 10% diskon jika memenuhi threshold


def format_rupiah(n: int) -> str:
    # 40000 -> "Rp 40.000"
    return "Rp " + f"{n:,}".replace(",", ".")


def input_int(prompt: str, min_value: int | None = None, max_value: int | None = None) -> int:
    while True:
        s = input(prompt).strip()
        if not s.isdigit():
            print("Input harus angka. Coba lagi.")
            continue
        val = int(s)
        if min_value is not None and val < min_value:
            print(f"Input minimal {min_value}. Coba lagi.")
            continue
        if max_value is not None and val > max_value:
            print(f"Input maksimal {max_value}. Coba lagi.")
            continue
        return val


def show_menu():
    print("=== SELAMAT DATANG DI LANCANG KUNING COFFEE ===")
    print(f"1. {MENU[1][0]}  - {format_rupiah(MENU[1][1])}")
    print(f"2. {MENU[2][0]}  - {format_rupiah(MENU[2][1])}")
    print(f"3. {MENU[3][0]}  - {format_rupiah(MENU[3][1])}")
    print("0. Selesai")


def main():
    show_menu()
    nama = input("Masukkan nama pelanggan: ").strip() or "[Nama]"

    total_kotor = 0
    total_item = 0
    pesanan = []  # simpan detail (opsional)

    while True:
        pilihan = input_int("\nPilih menu (0-3): ", min_value=0, max_value=3)
        if pilihan == 0:
            break

        jumlah = input_int("Jumlah: ", min_value=1)
        nama_menu, harga = MENU[pilihan]
        subtotal = harga * jumlah

        total_kotor += subtotal
        total_item += jumlah
        pesanan.append((nama_menu, jumlah, harga, subtotal))

        print(f"Subtotal sementara: {format_rupiah(subtotal)}")

        tambah = input("Tambah pesanan? (Y/T): ").strip().upper()
        while tambah not in ("Y", "T"):
            tambah = input("Masukkan hanya Y atau T: ").strip().upper()

        if tambah == "T":
            break

    # Hitung diskon
    if total_kotor >= DISCOUNT_THRESHOLD:
        diskon = int(total_kotor * DISCOUNT_RATE)
    else:
        diskon = 0

    total_bayar = total_kotor - diskon

    # Output struk (dibuat mirip gambar)
    print("\n\n=== STRUK PEMBAYARAN ===")
    print(f"Pelanggan: {nama}")
    print(f"Total Item: {total_item}")
    print("-------------------------------")
    print(f"Total Kotor : {format_rupiah(total_kotor)}")
    print(f"Diskon      : {format_rupiah(diskon)}")
    print("-------------------------------")
    print(f"TOTAL BAYAR : {format_rupiah(total_bayar)}")

    # (Opsional) tampilkan detail item
    # print("\nDetail Pesanan:")
    # for nm, jml, hrg, sub in pesanan:
    #     print(f"- {nm} x{jml} @ {format_rupiah(hrg)} = {format_rupiah(sub)}")


if __name__ == "__main__":
    main()