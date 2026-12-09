
# Dokumentasi Tugas 1

![Hasil Tugas 1](screenshot/hasil_tugas_1.png)

### Analisis 1 – Kategori Binary Tree

Berdasarkan struktur pohon yang telah dibuat, pohon tersebut tidak termasuk kategori Full Binary Tree, Complete Binary Tree, Perfect Binary Tree, maupun Skewed Binary Tree.

Hal ini karena node C hanya memiliki satu anak, yaitu F, sehingga tidak memenuhi syarat Full Binary Tree. Pohon juga bukan Complete Binary Tree karena posisi anak kiri C kosong, sedangkan anak kanannya terisi. Selain itu, pohon bukan Perfect Binary Tree karena tidak semua tingkat pohon terisi secara sempurna. Pohon juga bukan Skewed Binary Tree karena memiliki beberapa cabang.

### Dokumentasi Tugas 2

![Hasil Tugas 2](./screenshot/hasil_tugas_2.png)

### Analisis 2

Algoritma Post-Order Traversal (LRN) digunakan untuk menghitung ukuran total folder atau menghapus direktori karena prosesnya dimulai dari simpul anak terlebih dahulu, kemudian menuju simpul induk.

Pada penghitungan ukuran folder, sistem harus menghitung seluruh file dan subfolder terlebih dahulu sebelum mengetahui total ukuran folder utama. Begitu juga dalam proses penghapusan direktori, isi folder harus dihapus terlebih dahulu sebelum folder induknya dihapus.

Jika menggunakan Pre-Order, folder induk akan diproses terlebih dahulu sebelum bagian anaknya. Oleh karena itu, Post-Order lebih tepat digunakan karena prosesnya berjalan dari bawah ke atas.

### Dokumentasi Tugas 3

![Hasil Tugas 3](./screenshot/hasil_tugas_3.png)
### Analisis 3

Binary Tree tidak selalu dapat direkonstruksi secara unik jika hanya menggunakan urutan Preorder dan Postorder tanpa Inorder. Hal ini karena kedua traversal tersebut belum memberikan informasi yang cukup untuk menentukan posisi anak kiri dan anak kanan.

Contohnya, terdapat dua pohon berbeda:

**Pohon pertama:**
- A sebagai Root.
- B sebagai anak kiri A.

**Pohon kedua:**
- A sebagai Root.
- B sebagai anak kanan A.

Kedua pohon tersebut memiliki hasil traversal yang sama:

- Preorder: [A, B]
- Postorder: [B, A]

Dengan demikian, Preorder dan Postorder saja tidak selalu cukup untuk membangun Binary Tree secara unik. Inorder diperlukan sebagai informasi tambahan.

### Hasil Pengujian Otomatis (Unit Testing)

Pengujian otomatis dilakukan menggunakan modul unittest pada Python untuk memastikan seluruh fungsi Binary Tree berjalan dengan benar.

Pengujian meliputi:
1. Pengujian tinggi pohon, jumlah node, dan jumlah daun.
2. Pengujian tiga metode DFS Traversal.
3. Pengujian BFS atau Level-Order Traversal.
4. Pengujian rekonstruksi Binary Tree.

Hasil pengujian menunjukkan bahwa seluruh 4 test berhasil dijalankan.

### Dokumentasi Unit Testing

Berikut merupakan tangkapan layar hasil pengujian otomatis program menggunakan unittest.

![Hasil Unit Testing](./screenshot/hasil_unittest.png)

