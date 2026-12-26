# Day 3 · 同一个 ask 函数怎样调用不同模型？

在仓库根目录运行 `python 01-python/day03/multi_model.py`。[练习代码](../01-python/day03/multi_model.py) 在本地模拟回复，无需模型服务。

~~~text
DeepSeek回复：你好
GPT回复：你好
['你好']
['你好']
~~~

## 从调用追踪到实例

ask 调用 model.chat，实际实例决定用哪个实现。两个子类都用 super().chat(message) 复用父类的保存逻辑，然后打印自己的回复。抽象方法可以有方法体，子类仍要提供具体实现才能实例化。

## 调试记录

第一次把默认值 None 直接赋给 self.messages，追加时触发 AttributeError。改为在初始化时为每个实例创建列表。若改成默认参数 messages=[] 并直接赋值，两个实例会共享同一份默认列表。

验证时分别向两个模型发送 1 和 2，确认各自只保存一条，再清空第一个，第二个仍保留 2。只比较两份相同的“你好”输出，无法证明记录相互独立。

## DB-GPT 源码追踪

[MapOperator](https://github.com/eosphoros-ai/DB-GPT/blob/95e9ea01b/packages/dbgpt-core/src/dbgpt/core/awel/operators/common_operator.py#L135-L198) 在第 135 行定义初始化方法，第 144 行调用父类初始化。第 178 行优先选用传入的映射函数，否则使用 self.map。

第 196 行的 map 默认抛出 NotImplementedError。[RequestHandleOperator 第 27 行](https://github.com/eosphoros-ai/DB-GPT/blob/95e9ea01b/examples/awel/simple_dag_example.py#L23-L30) 重写了它，将请求对象转换为问候语。这里的默认方法在执行时抛错，练习中的抽象方法则在实例化时就能阻止缺少实现的子类。
