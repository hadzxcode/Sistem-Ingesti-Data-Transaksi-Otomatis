<h1 align="center">🛒 Sistem Ingesti Data Transaksi Otomatis</h1>

<p align="center">
  <strong>Simulasi sistem pemrosesan transaksi kasir supermarket secara real-time menggunakan Python.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python">
  <img src="https://img.shields.io/badge/Status-Selesai-success">
  <img src="https://img.shields.io/badge/Dibuat%20Dengan-Python-yellow">
</p>

---

## 📖 Tentang Proyek

Proyek ini merupakan simulasi **mesin ingesti data transaksi otomatis** pada sebuah kasir supermarket. Program akan membaca data transaksi yang dimasukkan secara terus-menerus (*data stream*), melakukan validasi data, membersihkan data yang tidak sesuai, menghitung diskon berdasarkan aturan yang ditentukan, serta menghasilkan laporan total pendapatan pada akhir proses.

Proyek ini dibuat sebagai implementasi konsep dasar pemrograman Python dalam studi kasus yang menyerupai proses bisnis di dunia nyata.

---

## ✨ Fitur

- 🔄 Memproses data transaksi secara berulang menggunakan `while`.
- 🛑 Menghentikan program dengan perintah `STOP` (tidak peka huruf besar/kecil).
- 🧹 Mendeteksi dan melewati data yang tidak sesuai format.
- 👤 Menolak transaksi pelanggan dengan usia di bawah 10 tahun.
- 💸 Menghitung diskon otomatis sebesar **15%** untuk transaksi minimal **Rp1.000.000**.
- 📊 Menghitung total pendapatan harian.
- 📋 Menghitung jumlah pelanggan dengan transaksi yang valid.
- 🖨️ Menampilkan ringkasan pendapatan di akhir program.

---

## 📝 Format Input

Masukkan data dengan format berikut:

```text
Nama,Umur,TotalBelanja
```

Contoh:

```text
Jihad,20,1500000
Andi,17,750000
Sarah,8,50000
STOP
```

---

## 📌 Aturan Program

| Kondisi | Hasil |
|---------|-------|
| Format data tidak lengkap | Data dilewati |
| Umur < 10 tahun | Transaksi ditolak |
| Total belanja ≥ Rp1.000.000 | Diskon 15% |
| Total belanja < Rp1.000.000 | Tidak mendapat diskon |
| Input `STOP` | Program selesai dan menampilkan laporan |

---

## 🧠 Konsep Python yang Digunakan

- Variabel
- Assignment Operator (`+=`)
- `while`
- `break`
- `continue`
- `if`, `elif`, `else`
- `split()`
- Type Casting (`int`, `float`)
- String Method (`upper`)
- f-String
- Validasi Data

---

## 💻 Contoh Output

```text
>> Transaksi JIHAD berhasil diproses: Rp 1,275,000.00

========================================
     RINGKASAN PENDAPATAN HARI INI
========================================
Total Pelanggan Valid : 1
Total Pendapatan      : Rp 1,275,000.00
========================================
```

---

## 🚀 Cara Menjalankan

1. Clone repository ini.

```bash
git clone https://github.com/hadzxcode/cashier-data-ingestion.git
```

2. Masuk ke folder proyek.

```bash
cd cashier-data-ingestion
```

3. Jalankan program.

```bash
python main.py
```

---

## 📂 Struktur Proyek

```text
📦 cashier-data-ingestion
├── main.py
└── README.md
```

---

## 👨‍💻 Dibuat Oleh

**Jihad Al Qudsi**

Mahasiswa Sistem Informasi • Frontend Developer

GitHub: https://github.com/hadzxcode

---

<p align="center">
⭐ Jika proyek ini bermanfaat, jangan lupa berikan <b>Star</b> pada repository ini.
</p>
