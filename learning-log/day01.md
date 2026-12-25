# Day 1 · Python 怎样找到并加载模块？

在 [练习目录](../01-python/day01/) 中运行下面的命令。

| 命令 | 观察结果 |
| --- | --- |
| `python calculator.py` | 直接运行时，模块名为 `__main__` |
| `python test_calculator.py` | 模块名为 `calculator`，两个 id 相同，最后输出 True |
| `python main.py` | 从 mymath 导入两个函数，依次输出 15 和 5 |
| `python test_path.py` | 打印当前解释器和模块搜索路径 |

## 从预测到验证

起初我以为每次 import 都会执行顶层代码。实验中，两次导入只打印了一次模块名。正常情况下，同一解释器按模块名从 sys.modules 复用对象。函数体要等调用才执行。只想在直接运行时做的测试，可以放进 `if __name__ == "__main__":`。

## 面试自测 · 为什么换一种启动方式就能导入？

在临时目录复现了这个例子。父目录有 calculator.py，子目录 tools/demo.py 中写入以下内容。

```python
import sys
print(sys.path[0])
import calculator
```

从父目录执行，结果如下。

| 命令 | 搜索路径首项 | 结果 |
| --- | --- | --- |
| `python tools/demo.py` | tools 目录 | ModuleNotFoundError |
| `python -m tools.demo` | 当前工作目录 | 导入成功 |

Python 还会检查其他搜索路径，但不会自动逐级向上查找。排查时先看 sys.executable，再看 sys.path。

## 源码追踪 · 从包入口找到类定义

[mymath 的初始化文件](../01-python/day01/mymath/__init__.py) 通过相对导入重新导出 add 和 subtract。显式导入可以直接使用这些名字。__all__ 控制通配符导入。

沿着 DB-GPT 的 [awel 包入口](https://github.com/eosphoros-ai/DB-GPT/blob/95e9ea01b/packages/dbgpt-core/src/dbgpt/core/awel/__init__.py) 找到了三个类。

- DAG 位于 dag/base.py 第 800 行。
- HttpTrigger 位于 trigger/http_trigger.py 第 329 行。
- MapOperator 位于 operators/common_operator.py 第 128 行。

下一步学习类和对象，读懂示例中的 `RequestHandleOperator()`。
