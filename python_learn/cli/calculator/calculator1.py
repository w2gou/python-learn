"""示例模块：打印问候语。

将原先的模块级函数与日志变量收拢到类 `Calculator1` 下，
并通过模块级别的 `run = Calculator1().run` 兼容既有协议。
"""

from __future__ import annotations

import ast
import logging
import operator as op
from typing import Any, Dict

from python_learn.module_base import RunReturn, RunFunc

# 允许的操作
BIN_OPS = {
    ast.Add: op.add, ast.Sub: op.sub, ast.Mult: op.mul,
    ast.Div: op.truediv, ast.FloorDiv: op.floordiv,
    ast.Mod: op.mod, ast.Pow: op.pow
}
UNARY_OPS = {ast.UAdd: op.pos, ast.USub: op.neg}


class Calculator1:
    """示例类：提供 `run` 方法作为模块入口。"""

    # 类级日志器，供实例方法使用
    _log = logging.getLogger(__name__)

    def run(self, params: Dict[str, Any]) -> RunReturn:
        print("简易计算器 REPL，输入表达式；输入 :q 退出")
        while True:
            try:
                s = self.read_nonempty_line()
                if s in (":q", ":quit", ":exit"):
                    break
                elif s is None:
                    continue
                else:
                    print(self.eval_expr(s))
            except SystemExit as e:
                print("错误：", e)

        return 0

    def read_nonempty_line(self, expr=">>> "):
        try:
            line = input(expr)
        except EOFError:
            return None
        except KeyboardInterrupt:
            return None

        if line.strip() == "":
            return None
        return line

    def eval_expr(self, expr: str) -> float:
        node = ast.parse(expr, mode="eval")

        def _eval(n):
            if isinstance(n, ast.Expression):
                return _eval(n.body)
            elif isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
                return n.value
            elif isinstance(n, ast.BinOp) and type(n.op) in BIN_OPS:
                # 递归计算左右子表达式的值
                left_val = _eval(n.left)
                right_val = _eval(n.right)
                return BIN_OPS[type(n.op)](left_val, right_val)
            elif isinstance(n, ast.UnaryOp) and type(n.op) in UNARY_OPS:
                return UNARY_OPS[type(n.op)](_eval(n.operand))
            elif isinstance(n, ast.Tuple):  # 禁止诸如 (1,2)
                raise ValueError("不支持元组")
            else:
                raise ValueError(f"不支持的语法: {ast.dump(n, include_attributes=False)}")

        return _eval(node)


# 模块默认入口：与解析器协议兼容 (run(params) -> int | None)
run: RunFunc = Calculator1().run
