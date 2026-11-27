import math

# Ini penjaganya, biar huruf bisa masuk tapi gak error
def tanya_angka(teks):
    while True:
        data = input(teks)
        try:
            return float(data)
        except:
            print("Ehh, yang dimasukin harus angka ya, bukan huruf! Coba lagi.")

# 1. Tabung Tanpa Tutup
def tabung_tanpa_tutup(r, t):
    volume = math.pi * r**2 * t
    luas = (math.pi * r**2) + (2 * math.pi * r * t)
    return volume, luas

# 2. Setengah Bola
def setengah_bola(r):
    volume = 2/3 * math.pi * r**3
    luas = 3 * math.pi * r**2
    return volume, luas

# 3. Volume Kubus
def volume_kubus(s):
    return s**3

# 4. Luas Balok
def luas_balok(p, l, t):
    return 2 * (p*l + p*t + l*t)

# ===== MENU UTAMA =====
while True:
    print("\n=== KALKULATOR BANGUN RUANG ===")
    print("1. Tabung Tanpa Tutup")
    print("2. Setengah Bola")
    print("3. Volume Kubus")
    print("4. Luas Balok")
    print("5. Keluar")
    
    pilih = input("Pilih (1-5): ")

    if pilih == "1":
        r = tanya_angka("Jari-jari: ")
        t = tanya_angka("Tinggi: ")
        print("\nRUMUS TABUNG TANPA TUTUP:")
        print("Volume = phi x r^2 x t")
        print("Luas   = (phi x r^2) + (2 x phi x r x t)")
        print(f"Volume = 3.14 x {r}^2 x {t}")
        print(f"Luas   = (3.14 x {r}^2) + (2 x 3.14 x {r} x {t})")
        v, l = tabung_tanpa_tutup(r, t)
        print(f"Hasil -> Volume: {v:.2f} | Luas: {l:.2f}")

    elif pilih == "2":
        r = tanya_angka("Jari-jari: ")
        print("\nRUMUS SETENGAH BOLA:")
        print("Volume = 2/3 x phi x r^3")
        print("Luas   = 3 x phi x r^2")
        print(f"Volume = 2/3 x 3.14 x {r}^3")
        print(f"Luas   = 3 x 3.14 x {r}^2")
        v, l = setengah_bola(r)
        print(f"Hasil -> Volume: {v:.2f} | Luas: {l:.2f}")

    elif pilih == "3":
        s = tanya_angka("Sisi kubus: ")
        print("\nRUMUS VOLUME KUBUS:")
        print("Volume = s x s x s")
        print(f"Volume = {s} x {s} x {s}")
        v = volume_kubus(s)
        print(f"Hasil -> Volume Kubus: {v}")

    elif pilih == "4":
        p = tanya_angka("Panjang: ")
        l = tanya_angka("Lebar: ")
        t = tanya_angka("Tinggi: ")
        print("\nRUMUS LUAS BALOK:")
        print("Luas = 2 x (p x l + p x t + l x t)")
        print(f"Luas = 2 x ({p} x {l} + {p} x {t} + {l} x {t})")
        luas = luas_balok(p, l, t)
        print(f"Hasil -> Luas Balok: {luas}")

    elif pilih == "5":
        print("\nTerima kasih sudah menggunakan kalkulator ini!")
        print("Dibuat oleh : NAURA JANNATI")
        print("Kelas       : X.1")
        break
    else:
        print("Pilihan tidak tersedia, silakan pilih 1-5")
