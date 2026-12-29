# STUDI KASUS 12
## Sistem Antrean Triage IGD RS Kanjuruhan Medika Menggunakan Min-Heap

### A. Deskripsi Studi Kasus

Pada sistem antrean IGD, pelayanan pasien tidak cukup hanya berdasarkan urutan kedatangan. Pasien dengan kondisi kritis harus mendapatkan penanganan lebih dahulu dibandingkan pasien dengan kondisi yang tidak terlalu darurat.

Oleh karena itu, digunakan struktur data **Min-Heap** untuk mengatur antrean pasien berdasarkan tingkat kegawatdaruratan. Semakin kecil angka prioritas, semakin tinggi tingkat kegawatdaruratan pasien.

### B. Tingkat Prioritas Pasien

| Prioritas | Kategori | Contoh Kondisi |
|---|---|---|
| 1 | Resusitasi/Kritis | Henti jantung, sesak napas berat |
| 2 | Emergency | Patah tulang terbuka, perdarahan aktif |
| 3 | Urgency | Demam tinggi, nyeri perut hebat |
| 4 | Semi-Urgency | Luka ringan, keseleo |
| 5 | Non-Urgency | Flu ringan, kontrol rutin |

### C. Tahap 1 – Simulasi Min-Heap

#### 1. Data Pasien

Berikut adalah enam pasien yang masuk ke dalam antrean IGD:

| No. | Nama Pasien | Prioritas |
|---|---|---|
| 1 | Andi – Demam Tinggi | 3 |
| 2 | Budi – Flu Ringan | 5 |
| 3 | Citra – Serangan Jantung | 1 |
| 4 | Deni – Patah Tulang | 2 |
| 5 | Eka – Luka Ringan | 4 |
| 6 | Fajar – Sesak Napas Berat | 1 |

#### 2. Proses Insert Lima Pasien Pertama

Setelah lima pasien pertama dimasukkan ke dalam Min-Heap, diperoleh susunan:

```text
[Citra(1), Deni(2), Andi(3), Budi(5), Eka(4)]
```

Citra berada pada posisi root karena memiliki angka prioritas paling kecil, yaitu 1.

#### 3. Proses Insert Pasien Keenam

Fajar dimasukkan dengan prioritas 1 karena mengalami sesak napas berat.

Susunan Min-Heap setelah Fajar dimasukkan:

```text
[Citra(1), Deni(2), Fajar(1), Budi(5), Eka(4), Andi(3)]
```

Citra tetap berada di posisi pertama karena memiliki prioritas yang sama dengan Fajar, tetapi datang lebih dahulu. Sistem menggunakan urutan kedatangan sebagai penentu jika terdapat prioritas yang sama.

#### 4. Extract Min Pertama

Operasi `extract_min()` pertama mengeluarkan pasien Citra – Serangan Jantung.

Elemen terakhir dipindahkan ke posisi root, kemudian dilakukan proses `sift-down` untuk mengembalikan aturan Min-Heap.

Hasil Min-Heap:

```text
[Fajar(1), Deni(2), Andi(3), Budi(5), Eka(4)]
```

#### 5. Extract Min Kedua

Operasi `extract_min()` kedua mengeluarkan pasien Fajar – Sesak Napas Berat.

Elemen terakhir dipindahkan ke posisi root, kemudian dilakukan proses `sift-down`.

Hasil Min-Heap:

```text
[Deni(2), Eka(4), Andi(3), Budi(5)]
```

**Kesimpulan Tahap 1:**

Min-Heap dapat mengatur antrean pasien berdasarkan tingkat kegawatdaruratan. Pasien dengan prioritas paling tinggi dilayani terlebih dahulu. Jika terdapat dua pasien dengan prioritas yang sama, pasien yang datang lebih dahulu akan dilayani lebih dahulu.

### D. Tahap 2 – Analisis Struktur Heap

#### 1. Menghitung Indeks Parent, Left Child, dan Right Child

Diketahui Fajar berada pada indeks ke-4 dalam array Min-Heap. Dengan menggunakan indeks mulai dari 0, rumus yang digunakan adalah:

- Parent = `(i - 1) // 2`
- Left Child = `2 * i + 1`
- Right Child = `2 * i + 2`

Diketahui:

```text
i = 4
```

Perhitungan:

**Parent:**

```text
(4 - 1) // 2 = 3 // 2 = 1
```

**Left Child:**

```text
2 * 4 + 1 = 9
```

**Right Child:**

```text
2 * 4 + 2 = 10
```

Hasil perhitungan:

| Posisi | Rumus | Hasil Indeks |
|---|---|---|
| Parent | (4 - 1) // 2 | 1 |
| Left Child | 2 × 4 + 1 | 9 |
| Right Child | 2 × 4 + 2 | 10 |

Indeks 9 dan 10 berada di luar ukuran heap yang berisi enam elemen. Artinya, Fajar tidak memiliki anak kiri maupun anak kanan.

#### 2. Alasan Elemen Terakhir Dipindahkan ke Root

Pada operasi `extract_min()`, elemen yang berada di root dihapus karena merupakan elemen dengan prioritas terkecil.

Untuk mempertahankan bentuk pohon biner lengkap, elemen terakhir pada array dipindahkan ke posisi root. Setelah itu, dilakukan proses `sift-down` untuk mengembalikan aturan Min-Heap.

#### 3. Alasan Menggunakan Sift-Down

Proses `sift-down` lebih efisien karena hanya melakukan pertukaran elemen berdasarkan posisi parent dan child pada heap.

Kompleksitas waktu `sift-down` adalah O(log n), sedangkan jika semua elemen digeser satu per satu setelah penghapusan, proses tersebut membutuhkan waktu O(n).

**Kesimpulan Tahap 2:**

Struktur Min-Heap menggunakan rumus indeks untuk menentukan hubungan antara parent dan child. Pemindahan elemen terakhir ke root serta proses `sift-down` dilakukan agar struktur heap tetap valid dan proses penghapusan berjalan lebih efisien.

### E. Tahap 3 – Implementasi Program TaskPriorityQueue

#### 1. Implementasi TaskPriorityQueue

Pada tahap ini dibuat kelas `TaskPriorityQueue` yang memanfaatkan struktur data Min-Heap untuk mengatur antrean pasien IGD berdasarkan tingkat prioritas.

Kelas ini memiliki beberapa fungsi:

1. `insert_task()`: memasukkan pasien ke dalam antrean berdasarkan tingkat prioritas.
2. `_sift_up()`: memperbaiki posisi elemen setelah proses penambahan.
3. `_sift_down()`: memperbaiki posisi elemen setelah proses penghapusan.
4. `peek_next_patient()`: melihat pasien yang akan dilayani berikutnya tanpa menghapusnya dari antrean.
5. `get_highest_priority_task()`: mengambil dan menghapus pasien dengan prioritas tertinggi.
6. `is_empty()`: memeriksa apakah antrean kosong.
7. `display_heap()`: menampilkan isi antrean Min-Heap.

#### 2. Fungsi peek_next_patient()

Fungsi `peek_next_patient()` digunakan untuk melihat pasien yang akan dilayani berikutnya tanpa menghapus pasien tersebut dari antrean.

Fungsi ini mengambil data pada indeks 0 atau root dari Min-Heap. Kompleksitas waktunya adalah O(1) karena hanya mengakses elemen pertama pada array.

Dengan adanya fungsi ini, petugas IGD dapat mengetahui pasien yang akan dilayani berikutnya tanpa mengubah susunan antrean.

#### 3. Hasil Pengujian Program

Berdasarkan program yang telah dibuat dan dijalankan, diperoleh urutan pelayanan pasien sebagai berikut:

| No. | Nama Pasien | Prioritas |
|---|---|---|
| 1 | Citra – Serangan Jantung | 1 |
| 2 | Fajar – Sesak Napas Berat | 1 |
| 3 | Deni – Patah Tulang | 2 |
| 4 | Andi – Demam Tinggi | 3 |
| 5 | Eka – Luka Ringan | 4 |
| 6 | Budi – Flu Ringan | 5 |

Hasil tersebut menunjukkan bahwa pasien dengan tingkat kegawatdaruratan tertinggi mendapatkan pelayanan terlebih dahulu.

#### 4. Analisis Hasil Program

Berdasarkan hasil pengujian, fungsi `TaskPriorityQueue` dapat mengatur antrean pasien menggunakan Min-Heap dengan baik.

Fungsi `insert_task()` berhasil memasukkan pasien berdasarkan prioritas, sedangkan fungsi `get_highest_priority_task()` berhasil mengambil pasien dengan prioritas tertinggi.

Fungsi `peek_next_patient()` juga berhasil menampilkan pasien berikutnya tanpa mengubah isi antrean. Selain itu, penggunaan penghitung urutan kedatangan membantu menjaga urutan pelayanan apabila terdapat pasien dengan tingkat prioritas yang sama.

**Kesimpulan Tahap 3:**

Implementasi `TaskPriorityQueue` menggunakan Min-Heap dapat membantu mengatur antrean pasien IGD secara lebih terstruktur dan efisien. Dengan adanya sistem prioritas, pasien yang mengalami kondisi kritis dapat diprioritaskan untuk mendapatkan penanganan terlebih dahulu.

### F. Kesimpulan Akhir

Berdasarkan seluruh tahapan yang telah dilakukan, dapat disimpulkan bahwa penggunaan struktur data Min-Heap pada sistem antrean triage IGD RS Kanjuruhan Medika dapat menjadi solusi untuk mengatur pelayanan pasien berdasarkan tingkat kegawatdaruratan.

Min-Heap memungkinkan pasien dengan prioritas paling tinggi berada pada posisi root sehingga dapat diakses dengan cepat. Operasi `insert`, `extract_min`, dan `peek_next_patient` membantu mengelola antrean secara efisien.

Dengan demikian, sistem antrean tidak hanya berdasarkan urutan kedatangan, tetapi juga mempertimbangkan kondisi kegawatdaruratan pasien sehingga pelayanan IGD dapat berjalan lebih teratur.

![Hasil Program Studi Kasus 1](screenshot/hasil_studi_kasus1.png)
![Hasil Program Studi Kasus 2](screenshot/hasil_studi_kasus2.png)

