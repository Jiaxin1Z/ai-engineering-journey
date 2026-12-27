# Day 4 · 两个模型能共享配置、各自保存消息吗？

[ChatModel](../01-python/day04/model_config.py) 把传入的配置保存为 self.config，同时在初始化时为每个实例创建一个消息列表。

## 复现实验

使用 Python 3.10+ 和 Pydantic 2，在 01-python/day04 目录运行以下 Python 代码。

~~~python
from model_config import ChatModel, ModelConfig

config = ModelConfig(name="DeepSeek")
a, b = ChatModel(config), ChatModel(config)
assert a.config is b.config
assert a.messages is not b.messages

a.config = ModelConfig(name="GPT")
print(a.config.name, b.config.name, config.name)
print(a is b, a.config is b.config)
~~~

实测输出为 GPT DeepSeek DeepSeek 和 False False。若把赋值改成 a.config.name = "GPT"，两个模型都会读到修改后的名字，因为它们仍然引用同一份配置。

## 对照 DB-GPT

[ContextBudgetTracker](https://github.com/eosphoros-ai/DB-GPT/blob/95e9ea01b/packages/dbgpt-core/src/dbgpt/agent/core/context/budget.py#L161-L172) 也直接保存传入的配置，并为每个实例单独初始化 token 历史列表。

[工作流示例](https://github.com/eosphoros-ai/DB-GPT/blob/95e9ea01b/examples/awel/simple_dag_example.py#L18-L29) 用 Field 声明必填姓名和默认年龄。MapOperator[TriggerReqBody, str] 表达从请求对象到字符串的映射。子类用 **kwargs 将关键字参数转交父类。

## 类型提示和校验

- [type_hints.py](../01-python/day04/type_hints.py) 依次输出 15、4.0、HelloWorld。最后一行刻意触发 TypeError，原因是整数与字符串无法直接相加。
- 运行 python model_config.py 可看到 Pydantic 将字符串 "0.8" 转成浮点数。gt=0 要求正数。str | None 允许空值，默认值 None 让调用者可以省略字段。
- chat 方法打印回复并保存消息，没有显式返回值，所以标注为 -> None。
