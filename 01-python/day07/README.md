# Mini LLM · 多模型并发调用练习

输入一个问题，观察三个模拟模型如何同时等待并分别计时。回复是输入内容的回显，无需 API 密钥。

在学习仓库根目录打开 PowerShell，使用 Python 3.10 或更新版本。环境中缺少 Pydantic 时先执行 `python -m pip install "pydantic>=2,<3"`。

~~~powershell
Set-Location 01-python/day07
python -m mini_llm.main
python -m unittest -v test_manager
~~~

建议先读 [Day 7 复盘](../../learning-log/day07.md)，再从 [main.py](mini_llm/main.py) 跟到 [manager.py](mini_llm/manager.py) 的 chat_all。把 Qwen 的配置加上 enabled=False，预计总等待时间从约 4 秒降至 3 秒。注册列表仍会显示 Qwen，但它不会收到消息。
