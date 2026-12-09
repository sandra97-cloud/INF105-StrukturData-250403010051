import unittest

from praktikum_09 import (
    TreeNode,
    BinaryTree,
    build_tree_from_traversal,
    calculate_total_size
)


class TestBinaryTree(unittest.TestCase):

    def setUp(self):
        root = TreeNode("A")
        root.left = TreeNode("B")
        root.right = TreeNode("C")
        root.left.left = TreeNode("D")
        root.left.right = TreeNode("E")
        root.right.right = TreeNode("F")

        self.tree = BinaryTree(root)

    def test_get_height(self):
        self.assertEqual(self.tree.get_height(), 2)

    def test_count_nodes(self):
        self.assertEqual(self.tree.count_nodes(), 6)

    def test_count_leaves(self):
        self.assertEqual(self.tree.count_leaves(), 3)

    def test_preorder(self):
        self.assertEqual(
            self.tree.preorder(self.tree.root),
            ["A", "B", "D", "E", "C", "F"]
        )

    def test_inorder(self):
        self.assertEqual(
            self.tree.inorder(self.tree.root),
            ["D", "B", "E", "A", "C", "F"]
        )

    def test_postorder(self):
        self.assertEqual(
            self.tree.postorder(self.tree.root),
            ["D", "E", "B", "F", "C", "A"]
        )

    def test_level_order(self):
        self.assertEqual(
            self.tree.level_order(),
            ["A", "B", "C", "D", "E", "F"]
        )

    def test_reconstruction(self):
        preorder = ["A", "B", "D", "E", "C", "F"]
        inorder = ["D", "B", "E", "A", "C", "F"]

        root = build_tree_from_traversal(preorder, inorder)
        pohon = BinaryTree(root)

        self.assertEqual(
            pohon.postorder_traversal(pohon.root),
            ["D", "E", "B", "F", "C", "A"]
        )
if __name__ == "__main__":
    unittest.main()