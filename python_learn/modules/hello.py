"""示例模块：打印问候语。"""

from __future__ import annotations

import logging
from typing import Any, Dict

from ..module_base import RunReturn

_log = logging.getLogger(__name__)


def run(params: Dict[str, Any]) -> RunReturn:
    """打印问候语。

    参数：
        params.message: 自定义消息，默认 "Hello"；
        params.name:    名称，默认 "World"。
    返回：
        0 或 None 表示成功。
    """
    message = str(params.get("message", "Hello"))
    name = str(params.get("name", "World"))
    text = f"{message}, {name}!"
    print(text)
    _log.info("hello 模块已输出：%s", text)
    return 0

