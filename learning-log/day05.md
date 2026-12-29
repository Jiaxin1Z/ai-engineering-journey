# Day 5 · 异常被抑制后，从哪里继续执行？

## 先预测，再验证

起初预测是 A C D B E。运行这段课堂示例，实际输出为 A C B E。

~~~python
class Test:
    def __enter__(self):
        print("A")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("B")
        return True


with Test() as obj:
    print("C")
    x = 10 / 0
    print("D")

print("E")
~~~

除零使执行流程立即离开 with 块，跳过 D。退出时打印 B，返回 True 抑制异常，接着执行块外的 E。若改为 False 且外层没有捕获异常，E 也不会执行。这里的 True 仅用于演示。

## DB-GPT 怎样管理工作流上下文？

[工作流示例](https://github.com/eosphoros-ai/DB-GPT/blob/95e9ea01b/examples/awel/simple_dag_example.py#L32-L35) 中的 dag 接收 __enter__ 返回的 DAG 实例。[DAG 的实现](https://github.com/eosphoros-ai/DB-GPT/blob/95e9ea01b/packages/dbgpt-core/src/dbgpt/core/awel/dag/base.py#L973-L980) 在进入时调用 DAGVar.enter_dag(self)，退出时调用 DAGVar.exit_dag()，默认返回 None，让异常向外传播。

## 计时装饰器

从仓库根目录运行 `python 01-python/day05/timer.py`。[timer.py](../01-python/day05/timer.py) 用 sleep 模拟约两秒的调用。wrapper 通过闭包保留原函数，用 `*args` 和 `**kwargs` 转发参数，返回原函数的结果。加上 @wraps(func) 后，chat.__name__ 显示 chat。

当前版本只统计成功返回的调用。若希望失败时也记录耗时，可以把计时代码放进 finally。
