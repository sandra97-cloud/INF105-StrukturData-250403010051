# PRAKTIKUM 11
## Pemodelan Graf (Adjacency Matrix & List) dan Algoritma Traversal (BFS & DFS)

### Identitas Mahasiswa
- Nama: Apolonia Alexandria Ongge
- NIM: 250403010051
- Mata Kuliah: Struktur Data
- Kelas: B

### Jawaban Analisis
#### Pertanyaan 1
**Perhatikan matriks hasil cetakan Anda untuk graf tak berarah (undirected). Pola simetri apa yang terlihat terhadap diagonal utama matriks? Mengapa pola tersebut berubah jika parameter directed=True diaktifkan?**

**Jawaban**

Pada graf tidak berarah (undirected), matriks ketetanggaan memiliki pola simetris terhadap diagonal utama. Artinya, nilai pada posisi baris dan kolom tertentu sama dengan posisi sebaliknya. Contohnya, nilai matriks [0][1] sama dengan [1][0], yaitu 1. Hal ini terjadi karena hubungan antar simpul berlaku dua arah.
Jika parameter directed=True diaktifkan, matriks tidak harus simetris karena graf berarah memiliki hubungan yang memperhatikan arah. Jadi, jika simpul 0 terhubung ke simpul 1, belum tentu simpul 1 terhubung kembali ke simpul 0.
![Hasil Tugas 1](screenshot/hasil_tugas_1.png)


#### Pertanyaan 2
**Jelaskan mengapa pada implementasi bfs(), perintah visited.add(neighbor) wajib dieksekusi tepat saat neighbor dimasukkan ke dalam queue (enqueue), dan bukan saat dikeluarkan (dequeue)**

**Jawaban**

Perintah visited.add(neighbor) harus dilakukan saat simpul dimasukkan ke dalam Queue (enqueue) agar simpul yang sudah ditemukan tidak dimasukkan berulang kali. Jika penandaan dilakukan saat simpul dikeluarkan (dequeue), simpul yang sama masih bisa dimasukkan beberapa kali oleh simpul tetangganya. Hal ini dapat menyebabkan duplikasi antrean dan proses penelusuran menjadi tidak efisien. Dengan menandai simpul sejak awal dimasukkan ke Queue, setiap simpul cukup diproses satu kali sehingga BFS berjalan lebih teratur dan terhindar dari pengulangan yang tidak diperlukan.
![Hasil Tugas 2](screenshot/hasil_tugas_2.png)

#### Pertanyaan 3
**Mengapa algoritma BFS selalu menjamin ditemukannya jalur terpendek berdasarkan jumlah sisi (unweighted shortest path), sedangkan DFS tidak menjamin hal tersebut?**

**Jawaban**

BFS menjamin ditemukannya jalur terpendek pada graf tidak berbobot karena proses penelusurannya dilakukan secara bertahap berdasarkan tingkat jarak dari simpul awal. BFS akan mengunjungi semua simpul yang memiliki jarak satu sisi terlebih dahulu, kemudian dilanjutkan ke jarak dua sisi, dan seterusnya. Dengan cara ini, jalur pertama yang ditemukan menuju simpul tujuan merupakan jalur dengan jumlah sisi paling sedikit. Sedangkan DFS tidak menjamin jalur terpendek karena algoritma ini menelusuri satu jalur sedalam mungkin terlebih dahulu sebelum kembali ke simpul sebelumnya. Akibatnya, DFS bisa menemukan jalur yang lebih panjang meskipun terdapat jalur lain yang lebih pendek.
![Hasil Tugas 3](screenshot/hasil_tugas_3.png)


#### Pertanyaan 4
![Hasil Tugas 4](screenshot/hasil_tugas_4.png)

