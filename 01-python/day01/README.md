# Day 1 · 一个函数如何被另一个文件使用？

1. 阅读 [greeting.py](greeting.py) 和 [demo.py](demo.py)。先猜两行输出，特别留意第二次调用省略了哪个参数。
2. 在仓库根目录运行下面的命令。

~~~powershell
python 01-python/day01/demo.py
~~~

3. 将默认年龄改为 20，再运行一次。哪一行变了？为什么？
4. 打开 [DB-GPT 示例](https://github.com/eosphoros-ai/DB-GPT/blob/95e9ea01b/examples/awel/simple_dag_example.py#L13-L35)，找出从 dbgpt.core.awel 导入的三个名字，以及它们各自第一次被使用的位置。

练习只用 Python。DB-GPT 示例把默认年龄放在请求模型里，练习把它放在函数参数里。试着解释两处默认值分别在什么时候生效。
