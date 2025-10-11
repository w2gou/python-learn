"""模块协议与类型别名。

约定：每个模块需暴露一个 `run(params: dict) -> int | None` 的可调用对象。
"""

from __future__ import annotations

from typing import Any, Callable, Dict, Protocol, runtime_checkable


RunReturn = int | None
RunParams = Dict[str, Any]
RunFunc = Callable[[RunParams], RunReturn]


@runtime_checkable
class Runnable(Protocol):
    """可运行实体协议。"""

    def __call__(self, params: RunParams, /) -> RunReturn:  # pragma: no cover - 简单协议
        ...

