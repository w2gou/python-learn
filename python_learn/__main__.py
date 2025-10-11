"""作为运行入口，支持两种方式：

1) `python -m python_learn`（推荐）
2) 直接运行文件：`python python_learn/__main__.py`
"""

from __future__ import annotations

import os
import sys


if __name__ == "__main__" and (__package__ is None or __package__ == ""):
    # 直接运行文件时，没有包上下文；将项目根目录加入 sys.path
    sys.path.append(os.path.dirname(os.path.dirname(__file__)))
    from python_learn.main import main as _main  # type: ignore
    raise SystemExit(_main())
else:
    # 以模块方式运行时的正常路径
    from .main import main as _main
    if __name__ == "__main__":
        raise SystemExit(_main())
