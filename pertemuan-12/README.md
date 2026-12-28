# PRAKTIKUM 12

## Implementasi Binary Heap (Min/Max-Heap), Heapify Up/Down, dan ADT Priority Queue

### Identitas Mahasiswa

- Nama: Apolonia Alexandria Ongge
- NIM: 250403010051
- Mata Kuliah: Struktur Data
- Kelas: B

### Jawaban Analisis
#### Pertanyaan 1
**Mengapa struktur Binary Heap sangat ideal direpresentasikan menggunakan Array 1D tanpa pointer (left/right) seperti pada Binary Search Tree?**

**Jawaban**
**Binary Heap sangat cocok direpresentasikan menggunakan Array 1D karena struktur Binary Heap merupakan pohon biner lengkap, sehingga setiap tingkat pohon terisi secara berurutan dari kiri ke kanan. Dengan bentuk tersebut, setiap elemen dapat disimpan secara berurutan di dalam array tanpa membutuhkan pointer untuk menghubungkan simpul induk dan anaknya. Hubungan antara parent dan child dapat ditentukan menggunakan rumus indeks. Untuk indeks 0-based, posisi parent adalah (i - 1) // 2, posisi left child adalah 2 * i + 1, dan posisi right child adalah 2 * i + 2. Penggunaan Array 1D juga lebih hemat memori karena tidak membutuhkan penyimpanan pointer tambahan seperti pada Binary Search Tree. Selain itu, akses elemen menjadi lebih mudah dan proses pertukaran elemen saat heapify dapat dilakukan secara langsung melalui indeks array. Oleh karena itu, Array 1D lebih sederhana dan efisien untuk merepresentasikan Binary Heap.**
![Hasil Tugas 1](screenshot/hasil_tugas_1.png)

#### Pertanyaan 2
**Diberikan Max-Heap Array: [90, 80, 70, 30, 10, 60, 50]. Tuliskan perubahan isi Array langkah demi langkah saat dilakukan operasi insert(95) lalu dilanjutkan dengan extract_max()!**

**Jawaban**
**Pada operasi `insert(95)`, angka 95 dimasukkan ke posisi terakhir array sehingga menjadi `[90, 80, 70, 30, 10, 60, 50, 95]`. Selanjutnya dilakukan proses *heapify up* dengan membandingkan 95 dengan parent-nya. Karena 95 lebih besar, dilakukan pertukaran secara bertahap dengan 30, 80, dan 90 hingga menghasilkan array `[95, 90, 70, 80, 10, 60, 50, 30]`. Setelah itu, dilakukan operasi `extract_max()` untuk mengambil nilai terbesar, yaitu 95. Elemen terakhir, yaitu 30, dipindahkan ke posisi root sehingga array menjadi `[30, 90, 70, 80, 10, 60, 50]`. Kemudian dilakukan proses *heapify down* dengan menukar 30 dengan 90, lalu dengan 80, hingga menghasilkan array akhir `[90, 80, 70, 30, 10, 60, 50]`. Dengan demikian, aturan Max-Heap kembali terpenuhi karena setiap parent memiliki nilai lebih besar daripada anak-anaknya.**
![Hasil Tugas 2](screenshot/hasil_tugas_2.png)


#### Pertanyaan 3
**Mengapa kita menyertakan variabel self._counter di dalam tuple (priority, self._counter, task_name) saat memasukkannya ke dalam MinHeap? Apa yang terjadi jika dua tugas memiliki nilai prioritas yang sama tanpa adanya self._counter?**

**Jawaban**
**Variabel self._counter digunakan sebagai pemecah seri (tie-breaker) untuk menjaga urutan FIFO (First In, First Out) ketika terdapat dua atau lebih tugas dengan nilai prioritas yang sama. Dengan adanya self._counter, tugas yang dimasukkan lebih dahulu akan dieksekusi lebih dahulu apabila memiliki prioritas yang sama. Misalnya, tugas Interrupt Keyboard dan Handle Memory Fault sama-sama memiliki prioritas 1, sehingga tugas yang dimasukkan lebih dahulu akan dikeluarkan lebih dahulu. Jika tidak menggunakan self._counter, MinHeap hanya membandingkan nilai prioritas dan tidak memiliki aturan yang jelas untuk menentukan urutan tugas dengan prioritas sama. Hal ini dapat menyebabkan urutan eksekusi tugas tidak konsisten atau tidak sesuai urutan kedatangannya. Oleh karena itu, self._counter diperlukan agar penjadwalan tugas CPU lebih teratur dan adil.**
![Hasil Tugas 3](screenshot/hasil_tugas_3.png)

#### Pertanyaan 4
**Jawaban**
![Hasil Tugas 4](screenshot/hasil_tugas_4.png)