total_pendapatan_hari_ini = 0
jumlah_pelanggan_valid = 0

while True :
    data = input('Masukkan data (Nama,Umur,TotalBelanja) atau ketik \'STOP\':')
    if data == 'STOP' or data == 'stop' or data == 'Stop' :
        break
    
    split_data = data.split(',')
    if len(split_data) != 3:
        print(">> Data kotor terdeteksi, melewati baris ini...")
        print('\n')
        continue
    
    data_nama = split_data[0].upper()
    data_umur = int(split_data[1])
    data_total_belanja = float(split_data[2])

    if data_umur < 10:
        print(">> Transaksi anak di bawah umur ditolak!")
        print('\n')
        continue
    elif data_umur >= 10:
        if data_total_belanja >= 1000000 :
            diskon = 0.15
            nominal_diskon = data_total_belanja * diskon
        else :
            diskon = 0
            nominal_diskon = data_total_belanja * diskon
    
    total_bayar = data_total_belanja - nominal_diskon
    total_pendapatan_hari_ini += total_bayar
    jumlah_pelanggan_valid += 1

    print(f'>> Transaksi {data_nama} berhasil diproses: Rp {total_bayar:,.2f}')
    print('\n')


print(f''' 
========================================
     RINGKASAN PENDAPATAN HARI INI
========================================
Total Pelanggan Valid :{jumlah_pelanggan_valid}
Total Pendapatan      : {total_pendapatan_hari_ini}
========================================
''')