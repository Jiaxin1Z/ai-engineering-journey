# Day 7 · Mini LLM 多模型并发调用

在 [main.py](../01-python/day07/mini_llm/main.py) 输入一个问题后，三个模拟模型各自保存这条消息，分别等待 2、3、4 秒，再原样回复。沿着一次调用读代码，先看 [config.py](../01-python/day07/mini_llm/config.py) 如何用 Pydantic 检查配置，再看 [base.py](../01-python/day07/mini_llm/base.py) 如何为每个实例创建独立的聊天记录。三个子类在 [models.py](../01-python/day07/mini_llm/models.py) 中实现同一个异步 chat 方法，[计时装饰器](../01-python/day07/mini_llm/decorators.py) 从第一个位置参数拿到模型实例，等待回复后打印模型名和耗时。[管理器](../01-python/day07/mini_llm/manager.py) 把模型名和实例存成字典，查不到时返回 None。最值得回看的地方是 chat_all：循环用 continue 跳过未启用的模型，先把每个 chat 调用产生的协程放进列表，最后用 await asyncio.gather(*tasks) 一起调度并按注册顺序收集回复。如果在循环里逐个 await，三次等待会累加到约 9 秒；让等待重叠后，本次实测只用了 4.010 秒。这个实验验证了本地并发流程，没有调用真实模型 API。

[运行项目和测试](../01-python/day07/)
