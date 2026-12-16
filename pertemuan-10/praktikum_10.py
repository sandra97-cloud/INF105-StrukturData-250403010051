class BSTNode:
    """Representasi satu simpul pada Binary Search Tree di memori Heap."""
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    """Implementasi Binary Search Tree (BST) Kustom dari Nol."""
    def __init__(self):
         self.root = None

    def insert(self, key):
        """Antarmuka publik untuk menyisipkan kunci baru ke BST."""
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if node is None:
            return BSTNode(key)
        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)
        return node
    
    def search(self, key):
        """Mencari apakah kunci ada di dalam BST. Mengembalikan True/False."""
        return self._search_recursive(self.root, key)
    def _search_recursive(self, node, key):
        if node is None:
            return False
        if key == node.key:
            return True
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)
        
    def inorder_traversal(self):
        """Mengembalikan daftar kunci terurut ascending (L-N-R)."""
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node, result):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)

    def find_min_node(self, node):
            """Mencari simpul dengan nilai kunci terkecil pada suatu subtree."""
            current = node

            while current is not None and current.left is not None:
                current = current.left

            return current
    
    def delete(self, key):
            """Antarmuka publik untuk menghapus simpul berdasarkan kunci."""
            self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node, key):
            if node is None:
                return None
            
            if key < node.key:
                node.left = self._delete_recursive(node.left, key)

            elif key > node.key:
                node.right = self._delete_recursive(node.right, key)

            else:
                if node.left is None:
                    return node.right 
                  
                elif node.right is None:
                    return node.left
                
                successor = self.find_min_node(node.right)

                node.key = successor.key

                node.right = self._delete_recursive(node.right, successor.key)
            
            return node
    
    def get_height(self, node):
            """Menghitung tinggi pohon."""
            if node is None:
                return -1

            left_height = self.get_height(node.left)
            right_height = self.get_height(node.right)

            return 1 + max(left_height, right_height)

    def get_balance_factor(self, node):
        """Menghitung faktor keseimbangan."""
        if node is None:
            return 0

        return (
            self.get_height(node.left)
            - self.get_height(node.right)
        )
    def right_rotate(self, y):
        """Melakukan rotasi kanan."""
        x = y.left
        T2 = x.right

        x.right = y
        y.left = T2

        return x

    def left_rotate(self, x):
        """Melakukan rotasi kiri."""
        y = x.right
        T2 = y.left

        y.left = x
        x.right = T2

        return y

if __name__ == "__main__":

    bst = BinarySearchTree()

    data = [50, 30, 70, 20, 40, 60, 80]

    for angka in data:
        bst.insert(angka)

    print("Data In-Order:", bst.inorder_traversal())
    print("Cari angka 40:", bst.search(40))
    print("Cari angka 99:", bst.search(99))


    print("\n=== PENGUJIAN DELETE BST ===")

    bst.delete(20)

    print(
        "Setelah menghapus 20:",
        bst.inorder_traversal()
    )

    bst.delete(30)

    print(
        "Setelah menghapus 30:",
        bst.inorder_traversal()
    )

    bst.delete(50)

    print(
        "Setelah menghapus 50:",
        bst.inorder_traversal()
    )

    print("Root baru:", bst.root.key)

    print("\n=== PENGUJIAN HEIGHT DAN BALANCE FACTOR ===")

    print("Tinggi pohon:", bst.get_height(bst.root))
    print(
        "Balance Factor Root:",
        bst.get_balance_factor(bst.root)
    )

    print("\n=== PENGUJIAN ROTASI AVL ===")

    bst_kanan = BinarySearchTree()
    for angka in [30, 20, 10]:
        bst_kanan.insert(angka)

    print("Sebelum rotasi kanan:", bst_kanan.inorder_traversal())

    bst_kanan.root = bst_kanan.right_rotate(bst_kanan.root)

    print("Setelah rotasi kanan:", bst_kanan.inorder_traversal())
    print("Root setelah rotasi kanan:", bst_kanan.root.key)

    bst_kiri = BinarySearchTree()
    for angka in [10, 20, 30]:
        bst_kiri.insert(angka)

    print("Sebelum rotasi kiri:", bst_kiri.inorder_traversal())

    bst_kiri.root = bst_kiri.left_rotate(bst_kiri.root)

    print("Setelah rotasi kiri:", bst_kiri.inorder_traversal())
    print("Root setelah rotasi kiri:", bst_kiri.root.key)
    print("\n=== EKSPERIMEN BALANCED VS SKEWED TREE ===")

    # Membuat pohon seimbang
    bst_balanced = BinarySearchTree()

    for angka in [40, 20, 60, 10, 30, 50, 70]:
        bst_balanced.insert(angka)

    print(
        "Tinggi Balanced Tree:",
        bst_balanced.get_height(bst_balanced.root)
    )

    print(
        "Balance Factor Balanced Tree:",
        bst_balanced.get_balance_factor(bst_balanced.root)
    )

    # Membuat pohon miring
    bst_skewed = BinarySearchTree()

    for angka in [10, 20, 30, 40, 50, 60, 70]:
        bst_skewed.insert(angka)

    print(
        "Tinggi Skewed Tree:",
        bst_skewed.get_height(bst_skewed.root)
    )

    print(
        "Balance Factor Skewed Tree:",
        bst_skewed.get_balance_factor(bst_skewed.root)
    )

  
