import persegi

while True:
    print("\n================================")
    print("       GEOMETRY CALCULATOR")
    print("================================")
    print("1. Persegi")
    print("2. Persegi Panjang")
    print("3. Segitiga")
    print("4. Lingkaran")
    print("0. Keluar")
    print("================================")

    pilihan = input("Pilihan: ")

    if pilihan == "1":
        sisi = float(input("Masukkan sisi: "))

        hasil_luas = persegi.luas(sisi)
        hasil_keliling = persegi.keliling(sisi)

        print("Luas     :", round(hasil_luas, 2))
        print("Keliling :", round(hasil_keliling, 2))

    elif pilihan == "2":
        pass

    elif pilihan == "3":
        pass

    elif pilihan == "4":
        pass

    elif pilihan == "0":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid.")
       

    
