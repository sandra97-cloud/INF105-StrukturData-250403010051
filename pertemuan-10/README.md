## Identitas
## NAMA: Apolonia Alexandria Ongge
## NIM:250403010051
## KELAS: B

## Pertanyaan Analisis 1

**Mengapa operasi inorder_traversal() pada struktur Binary Search Tree selalu menghasilkan urutan elemen dari kecil ke besar (ascending), terlepas dari bagaimana urutan data tersebut pertama kali disisipkan?**

**Jawaban:**

Operasi inorder_traversal() selalu menghasilkan data secara ascending karena Binary Search Tree memiliki aturan bahwa nilai pada node sebelah kiri harus lebih kecil dari node induknya, sedangkan nilai pada node sebelah kanan harus lebih besar. Proses inorder traversal mengunjungi node dengan urutan Left, Node, Right (L-N-R), sehingga data ditampilkan mulai dari nilai terkecil hingga terbesar. Oleh karena itu, meskipun urutan penyisipan datanya berbeda, hasil traversal tetap terurut selama aturan BST dipenuhi.
![Hasil Tugas 1](screenshot/hasil_tugas_1.png)

## Pertanyaan Analisis 2
**Pada Kasus 3 (penghapusan simpul dengan 2 anak), selain menggunakan In-Order Successor (nilai terkecil di subtree kanan), kita juga dapat menggunakan In-Order Predecessor. Di manakah letak In-Order Predecessor tersebut dan mengapa penggantian dengan salah satu dari keduanya tetap menjaga properti validitas BST?**

**Jawaban:**

In-Order Predecessor terletak pada node dengan nilai terbesar di subtree kiri dari node yang akan dihapus. Penggantian menggunakan In-Order Predecessor maupun In-Order Successor tetap menjaga validitas Binary Search Tree (BST), karena keduanya merupakan nilai terdekat dari node yang dihapus. In-Order Predecessor memiliki nilai lebih kecil dari node induknya, sedangkan In-Order Successor memiliki nilai lebih besar. Dengan demikian, aturan BST tetap terpenuhi, yaitu nilai pada node sebelah kiri harus lebih kecil dan nilai pada node sebelah kanan harus lebih besar.
![Hasil Tugas 2](screenshot/hasil_tugas_2.png)

## Pertanyaan Analisis 3

Jelaskan mengapa pustaka standar modern seperti std::map di C++ dan TreeMap di Java lebih memilih menggunakan Red-Black Tree dibandingkan AVL Tree untuk struktur penyimpanan key-value umum, meskipun pencarian pada AVL Tree sedikit lebih cepat?

**Jawaban:**

Red-Black Tree lebih banyak digunakan pada pustaka standar seperti std::map di C++ dan TreeMap di Java karena memiliki proses penyeimbangan pohon yang lebih sederhana dan efisien ketika terjadi penambahan maupun penghapusan data. Meskipun AVL Tree memiliki keseimbangan yang lebih ketat sehingga proses pencarian sedikit lebih cepat, AVL Tree membutuhkan lebih banyak rotasi untuk menjaga keseimbangannya. Sementara itu, Red-Black Tree dapat memberikan keseimbangan yang cukup baik dengan jumlah rotasi yang lebih sedikit, sehingga lebih efisien untuk operasi penyisipan, penghapusan, dan pencarian secara umum.
![Hasil Tugas 3](screenshot/hasil_tugas_3.png)

## Pertanyaan Analisis 4
![Hasil Tugas 4](screenshot/hasil_tugas_4.png)