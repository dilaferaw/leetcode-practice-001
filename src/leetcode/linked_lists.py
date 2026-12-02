from __future__ import annotations

from typing import Generic, TypeVar

T = TypeVar("T")


class SinglyNode(Generic[T]):
    def __init__(self, val: T, next: SinglyNode[T] | None = None) -> None:
        self.val = val
        self.next = next

    def __str__(self) -> str:
        return str(self.val)


class DoublyNode(Generic[T]):
    def __init__(
        self,
        val: T,
        next: DoublyNode[T] | None = None,
        prev: DoublyNode[T] | None = None,
    ) -> None:
        self.val = val
        self.next = next
        self.prev = prev

    def __str__(self) -> str:
        return str(self.val)


def showLinkedListForward(head: SinglyNode[T] | None) -> str:
    values: list[str] = []
    node = head
    while node is not None:
        values.append(str(node.val))
        node = node.next
    return " -> ".join(values)


def showLinkedListBackward(tail: DoublyNode[T] | None) -> str:
    values: list[str] = []
    node = tail
    while node is not None:
        values.append(str(node.val))
        node = node.prev
    return " -> ".join(values)
