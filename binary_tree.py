"""
Module: binary_tree

Implementation of a binary tree and basic operations on it.
"""
from __future__ import annotations

class BinaryTreeNode[T]:
    """ Representation of a node in a binary tree. """
    value: T
    left: BinaryTreeNode[T] | None
    right: BinaryTreeNode[T] | None

    def __init__(self, value: T) -> None:
        self.value = value
        self.left = None
        self.right = None


def size[T](node: BinaryTreeNode[T] | None) -> int:
    """ Returns the size of the tree rooted at this node.
    
    Examples:
    TODO: Add doctest examples
    """

    return 0 # dummy implementation
    

def height[T](node: BinaryTreeNode[T] | None) -> int:
    """ Returns the height of the tree rooted at this node.
    
    Examples:
    TODO: Add doctest examples
    """
    
    return 0 # dummy implementation


def search[T](node: BinaryTreeNode[T] | None, value: T) -> bool:
    """ Returns True if the value is in the tree rooted at node, False otherwise.
    
    Examples:
    TODO: Add doctest examples
    """
    
    return False # dummy implementation