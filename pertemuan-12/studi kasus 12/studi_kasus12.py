
class TaskPriorityQueue:
    def __init__(self):
        self.heap = []
        self.counter = 0

    # Memeriksa apakah antrean kosong
    def is_empty(self):
        return len(self.heap) == 0

    # Memasukkan pasien ke Min-Heap
    def insert_task(self, priority, task_name):
        task = (priority, self.counter, task_name)
        self.counter += 1

        self.heap.append(task)
        self._sift_up(len(self.heap) - 1)

    # Heapify Up
    def _sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2

            if self.heap[index][:2] < self.heap[parent][:2]:
                self.heap[index], self.heap[parent] = (
                    self.heap[parent],
                    self.heap[index]
                )
                index = parent
            else:
                break

    # Heapify Down
    def _sift_down(self, index):
        size = len(self.heap)

        while True:
            smallest = index
            left = 2 * index + 1
            right = 2 * index + 2

            if (
                left < size
                and self.heap[left][:2] < self.heap[smallest][:2]
            ):
                smallest = left

            if (
                right < size
                and self.heap[right][:2] < self.heap[smallest][:2]
            ):
                smallest = right

            if smallest != index:
                self.heap[index], self.heap[smallest] = (
                    self.heap[smallest],
                    self.heap[index]
                )
                index = smallest
            else:
                break

    # Melihat pasien berikutnya tanpa menghapus
    def peek_next_patient(self):
        if self.is_empty():
            raise IndexError("Antrean pasien kosong!")

        priority, counter, task_name = self.heap[0]
        return priority, task_name

    # Mengambil pasien dengan prioritas tertinggi
    def get_highest_priority_task(self):
        if self.is_empty():
            raise IndexError("Antrean pasien kosong!")

        minimum = self.heap[0]
        last = self.heap.pop()

        if not self.is_empty():
            self.heap[0] = last
            self._sift_down(0)

        return minimum[0], minimum[2]

    # Menampilkan isi heap
    def display_heap(self):
        for index, patient in enumerate(self.heap):
            print(
                f"Indeks {index}: "
                f"Prioritas {patient[0]} - {patient[2]}"
            )


# ==========================================
# SIMULASI SISTEM ANTREAN TRIASE IGD
# ==========================================

if __name__ == "__main__":

    print("=" * 55)
    print(" SISTEM ANTREAN TRIASE IGD")
    print(" RS KANJURUHAN MEDIKA")
    print("=" * 55)

    pq = TaskPriorityQueue()

    # Memasukkan enam pasien
    patients = [
        (3, "Andi - Demam Tinggi"),
        (5, "Budi - Flu Ringan"),
        (1, "Citra - Serangan Jantung"),
        (2, "Deni - Patah Tulang"),
        (4, "Eka - Luka Ringan"),
        (1, "Fajar - Sesak Napas Berat")
    ]

    print("\nTAHAP 1: MEMASUKKAN PASIEN")

    for priority, name in patients:
        pq.insert_task(priority, name)
        print(f"Pasien masuk: Level {priority} - {name}")

    print("\nArray Min-Heap:")
    pq.display_heap()

    # Fitur peek
    print("\nTAHAP 2: PEEK NEXT PATIENT")

    print("Pasien berikutnya:", pq.peek_next_patient())
    print("Peek sekali lagi:", pq.peek_next_patient())

    print("\nAntrean tidak berubah setelah peek:")
    pq.display_heap()

    # Melayani pasien
    print("\nTAHAP 3: URUTAN PELAYANAN PASIEN")

    nomor = 1

    while not pq.is_empty():
        patient = pq.get_highest_priority_task()

        print(
            f"{nomor}. Prioritas {patient[0]} "
            f"- {patient[1]}"
        )

        nomor += 1

    print("\nSemua pasien telah dilayani.")

    # Pengujian antrean kosong
    print("\nTAHAP 4: PENGUJIAN ANTREAN KOSONG")

    try:
        pq.peek_next_patient()
    except IndexError as error:
        print("Berhasil:", error)

    print("\nProgram selesai.")
