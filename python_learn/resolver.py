"""模块解析器：根据 module 规范解析到可调用对象。

支持以下写法：
- 短名：hello  ->  python_learn.modules.hello:run
- 完整模块：some.pkg.mod  ->  some.pkg.mod:run
- 完整路径：some.pkg.mod:callable  ->  导入后取指定属性（可多级）
"""

from __future__ import annotations

import importlib
from typing import Any

from .module_base import Runnable, RunFunc


def _as_attr_chain(obj: Any, attr_path: str) -> Any:
    cur = obj
    for part in attr_path.split("."):
        if not hasattr(cur, part):
            raise AttributeError(f"对象 {cur!r} 无属性 {part!r}")
        cur = getattr(cur, part)
    return cur


def resolve_module_callable(module_spec: str) -> RunFunc:
    """将 module 规范解析为可调用 `run(params)`。

    解析规则：
    - 存在冒号 `:` 时，冒号左侧视为导入路径，右侧为属性链（可选）。
    - 不存在冒号：
        - 包含点 `.` 则视为导入路径，默认属性 `run`；
        - 否则视为短名，映射到 `python_learn.modules.<name>:run`。
    """
    spec = module_spec.strip()
    if not spec:
        raise ValueError("空的模块规范 module_spec")

    if ":" in spec:
        mod_path, attr = spec.split(":", 1)
    else:
        mod_path, attr = (spec, None)

    # 短名映射
    if "." not in mod_path:
        mod_path = f"python_learn.modules.{mod_path}"

    module = importlib.import_module(mod_path)
    target = module
    # 属性链解析
    if attr:
        target = _as_attr_chain(module, attr)
    else:
        # 默认获取 run
        if not hasattr(module, "run"):
            raise AttributeError(f"模块 {mod_path!r} 未提供默认入口 'run'")
        target = getattr(module, "run")

    # 协议校验（可调用）
    if not isinstance(target, Runnable) and not callable(target):
        raise TypeError(f"解析结果不可调用：{target!r}")

    # 这里返回的对象按约定 `run(params)` 调用
    return target  # type: ignore[return-value]

