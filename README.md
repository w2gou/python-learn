# 模块化启动框架（Python，极简版）

无需配置文件，直接在代码中选择要运行的模块，每个模块暴露 `run(params: dict)` 入口。

## 快速开始

1) 打开 `python_learn/main.py:1`，修改：

```python
MODULE_SPEC = "hello"            # 或 "python_learn.modules.hello:run"
PARAMS = {"message": "Hello", "name": "Python"}
```

2) 运行：

```bash
python -m python_learn
```

## 新增模块

- 在 `python_learn/modules/` 下新增 `your_mod.py`，实现：

```python
def run(params: dict) -> int | None:
    # 在此编写你的逻辑
    return 0
```

- 可用短名：`MODULE_SPEC = "your_mod"`
- 或完整路径：`MODULE_SPEC = "python_learn.modules.your_mod:run"`

## 约定与错误处理

- 日志级别：`--log-level` 指定（默认 INFO）。
- 模块返回 `int` 作为退出码；返回 `None` 视为成功（0）。
