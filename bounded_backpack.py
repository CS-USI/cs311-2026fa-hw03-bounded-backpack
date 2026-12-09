# Homework 3: The Bounded Backpack - starter.
#
# Complete BoundedBackpack below. See HW3_The_Bounded_Backpack.md,
# Part B, for the full requirements.

import threading
import time


class BackpackTimeoutError(Exception):
    # Raised when push()/pop() waits longer than its timeout without success.
    pass


class BoundedBackpack:
    def __init__(self, capacity):
        self.capacity = capacity
        self._items = []
        self._condition = threading.Condition()

    def __len__(self):
        with self._condition:
            return len(self._items)

    def push(self, item, timeout=None):
        # Block while the backpack is full, waiting until space is
        # available (or `timeout` seconds elapse -> BackpackTimeoutError).
        # Insert at the top (LIFO), then wake any thread waiting in pop().
        # TODO
        raise NotImplementedError

    def pop(self, timeout=None):
        # Block while the backpack is empty, waiting until an item is
        # available (or `timeout` seconds elapse -> BackpackTimeoutError).
        # Remove and return the top item, then wake any thread waiting in push().
        # TODO
        raise NotImplementedError
