from __future__ import annotations

from typing import Any


class MemoryProtocolError(RuntimeError):
    pass


class MemoryValidationError(MemoryProtocolError):
    pass


class MemoryFactExistsError(MemoryValidationError):
    def __init__(self, fact_id: str, *, same_content: bool) -> None:
        super().__init__(f"memory fact already exists: {fact_id}")
        self.same_content = same_content


class MemoryPermissionError(MemoryProtocolError):
    pass


class MemoryLockError(MemoryProtocolError):
    pass


class MemoryExportPublishError(MemoryProtocolError):
    def __init__(self, message: str, *, result: Any) -> None:
        super().__init__(message)
        self.result = result
