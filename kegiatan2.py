## Membuat fungsi konversiSuhu
def konversiSuhu():
    ## Mengambil input dari user, lalu hilangkan spasinya
    teks = input("Masukkan perintah: ").replace(" ", "")

    ## Untuk input konversiSuhu(), parameter default 0 Celcius
    if teks == "konversiSuhu()":
        hasil = (0 * 9/5) + 32
        print(f"Suhu 0 Celcius setara dengan {hasil:.0f} Fahrenheit")
        return
    ## Mengambil parameter isi dari teks dalam kurung
    if teks.startswith("konversiSuhu(") and teks.endswith(")"):
        isi = teks[len("konversiSuhu("):-1]
        ## Mengubah isi dari string ke float
        if "=" in isi:
            satuan, nilai = isi.split("=")
            nilai = float(nilai)
            ## Jika satuannya C (Celcius)
            if satuan == "C":
                hasil = (nilai * 9/5) + 32
                print(f"Suhu {nilai:.0f} Celcius setara dengan {hasil:.0f} Fahrenheit")
            ## Jika satuannya F (Fahrenheit)
            elif satuan == "F":
                hasil = (nilai - 32) * 5/9
                print(f"Suhu {nilai:.0f} Fahrenheit setara dengan {hasil:.0f} Celcius")
        ## Jika parameternya hanya angka
        else:
            nilai = float(isi)
            hasil = (nilai * 9/5) + 32
            print(f"Suhu {nilai:.0f} Celcius setara dengan {hasil:.0f} Fahrenheit")

## Memanggil fungsi
konversiSuhu()