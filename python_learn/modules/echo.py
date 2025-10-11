"""示例模块：回显参数。"""

from __future__ import annotations

import json
from typing import Any, Dict

from ..module_base import RunReturn


def run(params: Dict[str, Any]) -> RunReturn:
    """将传入的 params 以 JSON 美化格式打印出来。"""
    print(json.dumps(params, ensure_ascii=False, indent=2, sort_keys=True))
    return 0

