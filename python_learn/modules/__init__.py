"""内置示例模块集合。

新增自定义模块时：
- 在本目录新增 `<name>.py` 文件并实现 `run(params)`；
- 在 `python_learn/main.py` 中将 `MODULE_SPEC` 改为 `<name>` 或完整路径
  `python_learn.modules.<name>:run`。
"""

__all__ = [
    "hello",
    "echo",
]
