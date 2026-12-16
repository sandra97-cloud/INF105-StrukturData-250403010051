
import unittest

from praktikum_10 import BinarySearchTree


class TestBinarySearchTree(unittest.TestCase):

    def setUp(self):
        self.bst = BinarySearchTree()

        data = [50, 30, 70, 20, 40, 60, 80]

        for angka in data:
            self.bst.insert(angka)

    def test_insert_and_inorder(self):
        self.assertEqual(
            self.bst.inorder_traversal(),
            [20, 30, 40, 50, 60, 70, 80]
        )

    def test_search(self):
        self.assertTrue(self.bst.search(40))
        self.assertFalse(self.bst.search(99))

    def test_delete_leaf_node(self):
        self.bst.delete(20)

        self.assertEqual(
            self.bst.inorder_traversal(),
            [30, 40, 50, 60, 70, 80]
        )

    def test_delete_node_one_child(self):
        self.bst.delete(20)
        self.bst.delete(30)

        self.assertEqual(
            self.bst.inorder_traversal(),
            [40, 50, 60, 70, 80]
        )

    def test_delete_node_two_children(self):
        self.bst.delete(50)

        self.assertEqual(
            self.bst.inorder_traversal(),
            [20, 30, 40, 60, 70, 80]
        )

    def test_get_height(self):
        self.assertEqual(
            self.bst.get_height(self.bst.root),
            2
        )

    def test_get_balance_factor(self):
        self.assertEqual(
            self.bst.get_balance_factor(self.bst.root),
            0
        )

    def test_right_rotate(self):
        bst = BinarySearchTree()

        for angka in [30, 20, 10]:
            bst.insert(angka)

        bst.root = bst.right_rotate(bst.root)

        self.assertEqual(bst.root.key, 20)
        self.assertEqual(
            bst.inorder_traversal(),
            [10, 20, 30]
        )

    def test_left_rotate(self):
        bst = BinarySearchTree()

        for angka in [10, 20, 30]:
            bst.insert(angka)

        bst.root = bst.left_rotate(bst.root)

        self.assertEqual(bst.root.key, 20)
        self.assertEqual(
            bst.inorder_traversal(),
            [10, 20, 30]
        )


if __name__ == "__main__":
    unittest.main()


