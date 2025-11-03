percobaan = 0
while percobaan < 3 :
    PIN_admin = input ("4 digit nim terakhir : ")
    if PIN_admin == "3004" :
        pin = "benar"
        print ("benar")
        break
    else :
        percobaan += 1 
        print ("PIN salah")
else:
    print("Kesempatan habis. Program selesai, transaksi tidak bisa dilakukan.")
    exit()
while True : 
    print ("==== DAFTAR FILM====")
    print ("1. CONJURING= Rp 100.000")
    print ("2. DANUR = Rp 75.000")
    print ("3. KUYANG = Rp 60.000")
    print ("4. PENGABDI SETAN = Rp 80.000")

    film1 = "CONJURING"
    harga1= 100000
    film2 = "DANUR"
    harga2= 75000
    film3= "KUYANG"
    harga3= 60000
    film4= "PENGABDI SETAN"
    harga4= 80000
     
    pilihan = int(input("Pilih nomor film: "))
    if pilihan == 1:
        film = film1
        harga = harga1
    elif pilihan == 2:
        film = film2
        harga = harga2
    elif pilihan == 3:
        film = film3
        harga = harga3
    elif pilihan == 4:
        film = film4
        harga = harga4
    else:
        print("Pilihan tidak tersedia, coba lagi!")
        continue

    print("Anda memilih:", film ,"Rp ", harga)

    jumlah = int(input("Masukkan jumlah tiket: "))
    if jumlah <= 0:
        print("Jumlah tiket harus lebih dari 0!")
        continue

    total = harga * jumlah
    print("Total harga untuk", jumlah,"tiket", film ,"adalah","Rp", total)

    ulang = input("Apakah ingin melakukan transaksi lagi? (ya/tidak): ")
    if ulang != "ya":
        print("Terima kasih, program selesai.")
        break