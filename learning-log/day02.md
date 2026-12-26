# Day 2 · 为什么两个模型的聊天记录能互不影响？

在 [练习目录](../01-python/day02/) 运行 `python llm.py`，两个实例的类型相同，身份比较结果为 False。执行 `b = a` 后，两个名字引用同一个实例。再执行 `b = LLM()`，只有 b 指向新实例。

## 聊天记录隔离

[ChatModel](../01-python/day02/chat_model.py) 用类属性 platform 保存共享的平台名。每次调用初始化方法时，self.messages = [] 都会创建一份独立的列表。如果把空列表写成类属性，两个实例执行 append 时就可能改到同一份记录。

运行 `python chat_model.py`，清空第一个模型后，第二个模型仍保留自己的消息。

```text
['你好', '介绍一下Python']
['什么是AI']
[]
['什么是AI']
```

## 两次调试

- TypeError：类属性不能自动成为函数的参数默认值。把 temperature=0.7 写进方法签名，并去掉多余的必填参数。
- AttributeError：一开始把消息列表的初始化放进了入口判断，直接运行成功，导入时却缺少 messages。现在每个实例都初始化列表，只有演示代码放在入口判断下。运行 `python -c "import chat_model"` 应安静退出。

## DB-GPT 怎样区分谁说了什么？

[OnceConversation 的初始化方法](https://github.com/eosphoros-ai/DB-GPT/blob/95e9ea01b/packages/dbgpt-core/src/dbgpt/core/interface/message.py#L789-L805) 保存 user_name、sys_code、summary 等实例属性。

[两个消息方法](https://github.com/eosphoros-ai/DB-GPT/blob/95e9ea01b/packages/dbgpt-core/src/dbgpt/core/interface/message.py#L859-L896) 分别用 HumanMessage 和 AIMessage 表示用户发言和模型回复。默认追加时，[公共方法](https://github.com/eosphoros-ai/DB-GPT/blob/95e9ea01b/packages/dbgpt-core/src/dbgpt/core/interface/message.py#L817-L825) 记录轮次等信息，再把消息对象加入列表。

下次自测：如果用户和模型都说了“你好”，只保存字符串还能可靠地区分发言者吗？
