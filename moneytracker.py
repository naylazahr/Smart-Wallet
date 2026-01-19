pemasukan = int(inpt("Masukkan Jumlah Uang Pemasukan: "))
pengeluaran = int(input("Masukkan Rancangan Pengeluaran: "))

sisa = pemasukan-pengeluaran

if sisa > 0 : 
    print("Sisa Uang Bulan ini:", sisa)
    print("Pemasukan Aman")
elif sisa==0 :
    print("Uang habis pas-pasan")
else :
    print("Pengeluaaran melebihi pemasukan")
    print("Kerugian:", sisa)

print("Kode ini saya buat dari Codespace")
