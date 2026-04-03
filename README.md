# Sistem Inferensi Fuzzy dengan scikit-fuzzy

Repositori ini berisi dua implementasi sistem inferensi fuzzy (Fuzzy Inference System / FIS) menggunakan metode Mamdani berbasis library `scikit-fuzzy` di Python. Kedua sistem dibangun untuk domain yang berbeda namun menggunakan pendekatan yang sama: mendefinisikan himpunan fuzzy pada variabel input dan output, menyusun aturan fuzzy, lalu melakukan komputasi untuk menghasilkan nilai output yang crisp melalui proses defuzzifikasi.

## Persyaratan

- Python 3.8 atau lebih baru
- numpy
- scikit-fuzzy
- matplotlib (dibutuhkan oleh scikit-fuzzy untuk visualisasi)

## Instalasi

```bash
pip install numpy scikit-fuzzy matplotlib
```

## Tugas 1: Sistem Penentuan Stok Makanan Pet Shop

**File:** `01-udinpetshop.py`

### Deskripsi

Sistem ini digunakan untuk menentukan jumlah stok makanan hewan yang perlu disediakan oleh sebuah pet shop. Keputusan diambil berdasarkan empat variabel input, yaitu jumlah barang terjual, tingkat permintaan pasar, harga per item, dan profit yang diperoleh.

### Variabel Input

| Variabel | Rentang | Himpunan Fuzzy |
|---|---|---|
| Barang Terjual | 0 - 100 | Rendah, Sedang, Tinggi |
| Permintaan | 0 - 300 | Rendah, Sedang, Tinggi |
| Harga per Item | 0 - 10 | Murah, Sedang, Mahal |
| Profit | 0 - 4 | Rendah, Sedang, Tinggi |

Nilai harga per item merepresentasikan satuan dalam ribuan rupiah (misal: nilai 2.5 berarti Rp 25.000), dan profit dalam satuan juta rupiah.

### Variabel Output

| Variabel | Rentang | Himpunan Fuzzy |
|---|---|---|
| Stok Makanan | 0 - 10 | Sedang, Banyak |

### Fungsi Keanggotaan

Variabel input menggunakan fungsi segitiga (`trimf`), kecuali `profit` yang pada himpunan "Tinggi" menggunakan fungsi trapesium (`trapmf`). Output juga menggunakan fungsi segitiga.

### Aturan Fuzzy

Sistem ini menggunakan 6 aturan IF-THEN, di antaranya:

- Jika barang terjual **Tinggi**, permintaan **Tinggi**, harga **Murah**, dan profit **Tinggi**, maka stok **Banyak**.
- Jika barang terjual **Tinggi**, permintaan **Tinggi**, harga **Murah**, dan profit **Sedang**, maka stok **Sedang**.
- Jika barang terjual **Sedang**, permintaan **Tinggi**, harga **Murah**, dan profit **Tinggi**, maka stok **Banyak**.
- Jika barang terjual **Rendah**, permintaan **Rendah**, harga **Sedang**, dan profit **Sedang**, maka stok **Sedang**.

### Contoh Input dan Output

```
barang_terjual  = 80
permintaan      = 255
harga_per_item  = 2.5  (Rp 25.000)
profit          = 3.5  (Rp 3.500.000)
```

Output yang dihasilkan adalah nilai crisp dari variabel `stok_makanan` yang merepresentasikan rekomendasi kuantitas stok (dalam skala 0-10).

## Tugas 2: Sistem Evaluasi Kepuasan Pelayanan Masyarakat

**File:** `02-pelayananmasyarakat.py`

### Deskripsi

Sistem ini digunakan untuk mengevaluasi tingkat kepuasan masyarakat terhadap pelayanan publik. Penilaian dilakukan berdasarkan empat aspek pelayanan sebagai input, dan menghasilkan satu nilai output berupa tingkat kepuasan keseluruhan.

### Variabel Input

| Variabel | Rentang | Himpunan Fuzzy |
|---|---|---|
| Kejelasan Informasi | 0 - 100 | Tidak Memuaskan, Cukup Memuaskan, Memuaskan |
| Kejelasan Persyaratan | 0 - 100 | Tidak Memuaskan, Cukup Memuaskan, Memuaskan |
| Kemampuan Petugas | 0 - 100 | Tidak Memuaskan, Cukup Memuaskan, Memuaskan |
| Ketersediaan Sarpras | 0 - 100 | Tidak Memuaskan, Cukup Memuaskan, Memuaskan |

### Variabel Output

| Variabel | Rentang | Himpunan Fuzzy |
|---|---|---|
| Kepuasan Pelayanan | 0 - 400 | Tidak Memuaskan, Kurang Memuaskan, Cukup Memuaskan, Memuaskan, Sangat Memuaskan |

### Fungsi Keanggotaan

Seluruh variabel, baik input maupun output, menggunakan fungsi trapesium (`trapmf`), kecuali himpunan "Cukup Memuaskan" pada setiap input yang menggunakan fungsi segitiga (`trimf`). Penggunaan trapesium memungkinkan representasi yang lebih lebar pada batas-batas kategori penilaian.

### Aturan Fuzzy

Sistem ini menggunakan **81 aturan IF-THEN** yang mencakup seluruh kombinasi dari 3 himpunan fuzzy pada 4 variabel input (3⁴ = 81). Aturan disusun berdasarkan logika peningkatan kepuasan secara bertahap seiring meningkatnya nilai input. Berikut beberapa contoh aturan:

- Jika semua aspek **Tidak Memuaskan**, maka kepuasan **Kurang Memuaskan**.
- Jika kejelasan informasi **Tidak Memuaskan**, persyaratan **Tidak Memuaskan**, kemampuan petugas **Memuaskan**, dan sarpras **Memuaskan**, maka kepuasan **Memuaskan**.
- Jika kejelasan informasi **Tidak Memuaskan**, persyaratan **Memuaskan**, kemampuan petugas **Memuaskan**, dan sarpras **Memuaskan**, maka kepuasan **Sangat Memuaskan**.
- Jika kejelasan informasi **Cukup Memuaskan**, persyaratan **Cukup Memuaskan**, kemampuan petugas **Memuaskan**, dan sarpras **Memuaskan**, maka kepuasan **Sangat Memuaskan**.
- Jika semua aspek **Memuaskan**, maka kepuasan **Sangat Memuaskan**.

### Contoh Input dan Output

```
kejelasan_informasi      = 80
kejelasan_persyaratan    = 60
kemampuan_petugas        = 50
ketersediaan_sarpras     = 90
```

Output yang dihasilkan adalah nilai crisp dari variabel `kepuasan_pelayanan` dalam skala 0-400, yang mencerminkan tingkat kepuasan agregat terhadap layanan publik.

## Cara Menjalankan

Jalankan masing-masing skrip dari terminal:

```bash
python 01-udinpetshop.py
python 02-pelayananmasyarakat.py
```

Setiap skrip akan mencetak nilai output crisp ke konsol dan menampilkan visualisasi fungsi keanggotaan untuk setiap variabel menggunakan matplotlib, termasuk visualisasi hasil inferensi pada variabel output.
