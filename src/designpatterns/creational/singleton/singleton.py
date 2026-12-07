from __future__ import annotations

import threading
from typing import ClassVar


class Singleton:
    """A configuration registry that exists only once per process.

    Deliberately without __init__: Python calls __init__ on every Singleton() call,
    even when __new__ returns the existing instance, and would reset its state.
    The state is set up once, in __new__.
    """

    _instance: ClassVar[Singleton | None] = None
    _lock: ClassVar[threading.Lock] = threading.Lock()

    _settings: dict[str, str]

    def __new__(cls) -> Singleton:
        instance = cls._instance
        if instance is None:
            with cls._lock:
                # check again: another thread may have created it while we waited for the lock
                instance = cls._instance
                if instance is None:
                    instance = super().__new__(cls)
                    instance._settings = {}
                    cls._instance = instance
        return instance

    def set(self, key: str, value: str) -> None:
        self._settings[key] = value

    def get(self, key: str) -> str:
        return self._settings[key]
