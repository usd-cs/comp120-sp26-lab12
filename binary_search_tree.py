"""
Module: binary_search_tree

Implementation of a binary *search* tree (BST) and basic operations on it.

A binary search tree is a binary tree where for each node, all elements in the left subtree are
less than (or equal to) the node, and all elements in the right subtree are greater than the node.
"""
from __future__ import annotations

class BinaryTreeNode[T]:
    """ Representation of a node in a binary search tree. """
    value: T
    left: BinaryTreeNode[T] | None
    right: BinaryTreeNode[T] | None

    def __init__(self, value: T) -> None:
        self.value = value
        self.left = None
        self.right = None


def bst_insert(node: BinaryTreeNode[int], value: int) -> None:
    """
    Inserts the value into the tree rooted at node, maintaining the binary search tree property.
    
    Examples:
    >>> node = BinaryTreeNode(2)
    >>> is_bst(node)
    True
    >>> bst_insert(node, 1)
    >>> is_bst(node)
    True
    >>> bst_insert(node, 3)
    >>> is_bst(node)
    True
    """
    if value <= node.value:
        if node.left is None:
            node.left = BinaryTreeNode(value)
        else:
            bst_insert(node.left, value)
    else:
        if node.right is None:
            node.right = BinaryTreeNode(value)
        else:
            bst_insert(node.right, value)


def is_bst(node: BinaryTreeNode[int] | None) -> bool:
    """
    Returns True if the tree rooted at node is a binary search tree, False otherwise.
    
    Examples:
    TODO: Add doctest examples
    """
    
    return False # dummy implementation

def bst_get_min(node: BinaryTreeNode[int]) -> int:
    """
    Returns the minimum value in the tree rooted at node.
    
    Examples:
    TODO: Add doctest examples
    """

    return node.value # dummy implementation


def bst_search(node: BinaryTreeNode[int] | None, value: int) -> bool:
    """
    Returns True if the value is in the tree rooted at node, False otherwise.
    
    Examples:
    TO DO: Add doctest examples
    """
    
    return False # dummy implementation