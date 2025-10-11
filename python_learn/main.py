"""主入口：在代码中选择并运行模块（无任何启动参数）。

快速上手：直接修改下方 `MODULE_SPEC` 与 `PARAMS` 常量即可。

示例：
    - 修改 `MODULE_SPEC = "hello"` 或 "python_learn.modules.hello:run"
    - 修改 `PARAMS = {"message": "Hi"}`

约定：被启动的模块需暴露 `run(params: dict) -> int | None` 可调用对象。
"""

from __future__ import annotations

import logging
from typing import Any, Dict

from . import __name__ as pkg_name
from .cli.calculator import calculator1

# 直接在这里修改默认模块与参数，以便快速学习与开发
PARAMS: Dict[str, Any] = {"message": "Hello", "name": "Python"}


def main(argv: list[str] | None = None) -> int:
    """程序入口（零参数）。

    - 从 `MODULE_SPEC` 与 `PARAMS` 读取；
    - 解析模块并执行其 `run(params)`。
    """
    # 初始化日志（如需更多控制，直接修改本函数）
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    log = logging.getLogger(pkg_name)

    params: Dict[str, Any] = dict(PARAMS)

    # 执行模块
    try:
        result = calculator1.run(params)
    except SystemExit as e:
        raise e
    except Exception as exc:  # noqa: BLE001 - 运行期错误按失败处理
        log.exception("模块运行异常：%s", exc)
        return 3

    # 规范化退出码
    if isinstance(result, int):
        return result
    return 0
