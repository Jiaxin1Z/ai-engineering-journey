# Day 6 · 三次模拟请求为什么只等了约四秒？

从仓库根目录执行 `python 01-python/day06/async_models.py`。[练习脚本](../01-python/day06/async_models.py) 使用 asyncio.sleep 模拟三次独立等待，没有调用真实模型。

| 方式 | 预计耗时 | 本次实测 |
| --- | --- | --- |
| 逐个 await | 2 + 3 + 4 秒 | 9.027 秒 |
| create_task 调度，gather 汇总 | 约 4 秒 | 4.001 秒 |

顺序执行时，上一次调用结束后才开始下一次。并发时，一个任务等待期间，事件循环能推进其他任务。gather(*tasks) 把列表展开为三个参数，结果按传入顺序排列。若换成 time.sleep，事件循环所在的线程就会阻塞。

## 两个调试发现

- from time import time 导入的是函数。要用 time.perf_counter()，应导入 time 模块。
- timer 在装饰阶段直接返回包装函数，所以用普通 def。wrapper 需要 await 原协程完成再停止计时，所以用 async def。

## DB-GPT 源码追踪

[示例 map](https://github.com/eosphoros-ai/DB-GPT/blob/95e9ea01b/examples/awel/simple_dag_example.py#L23-L29) 只拼接字符串，但仍遵循 [MapOperator 的异步方法签名](https://github.com/eosphoros-ai/DB-GPT/blob/95e9ea01b/packages/dbgpt-core/src/dbgpt/core/awel/operators/common_operator.py#L196)。直接调用得到协程对象，等待完成才得到字符串。

[任务层的 _apply_func](https://github.com/eosphoros-ai/DB-GPT/blob/95e9ea01b/packages/dbgpt-core/src/dbgpt/core/awel/task/task_impl.py#L110-L115) 会判断传入的函数是否为协程函数。这个分支也支持同步函数。节点负责转换数据，任务层负责选择调用方式。

自测：若把三次模拟等待改成 3、1、2 秒，完成顺序和结果列表顺序分别是什么？
