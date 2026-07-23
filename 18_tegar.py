def fungsi_ganjil_genap(angka):
    """Fungsi untuk menentukan ganjil/genap."""
    if angka % 2 == 0:
        return f"-> Angka {angka} adalah GENAP."
    else:
        return f"-> Angka {angka} adalah GANJIL."


def fungsi_luas_persegi(sisi):
    """Fungsi untuk menghitung luas persegi (Rumus: Sisi x Sisi)."""
    luas = sisi * sisi
    return luas


def tampilkan_menu():
    """Fungsi utama untuk menampilkan pilihan menu."""
    while True:
        print("\n=== MENU PROGRAM MULTIFUNGSI ===")
        print("1. Cek Angka Ganjil / Genap")
        print("2. Hitung Luas Persegi")
        print("3. Keluar dari Program")
        print("================================")
        
        pilihan = input("Pilih menu (1/2/3): ")
        if pilihan == '1':
            teks_input = input("\nMasukkan angka yang ingin dicek: ")
            try:
                angka = int(teks_input)
                hasil = fungsi_ganjil_genap(angka)
                print(hasil)
            except ValueError:
                print("-> Error: Harap masukkan angka bulat yang valid!")
        elif pilihan == '2':
            teks_input = input("\nMasukkan panjang sisi persegi (cm): ")
            try:
                sisi = int(teks_input) 
                if sisi <= 0:
                    print("-> Panjang sisi harus lebih besar dari 0!")
                else:
                    luas = fungsi_luas_persegi(sisi)
                    print(f"-> Luas persegi dengan sisi {sisi} adalah: {luas}")
            except ValueError:
                print("-> Error: Harap masukkan angka yang valid!")
        elif pilihan == '3':
            print("\nTerima kasih telah menggunakan program ini. Sampai jumpa!")
            break 
        else:
            print("\n-> Pilihan tidak valid! Silakan pilih nomor 1 sampai 3.")



tampilkan_menu()
