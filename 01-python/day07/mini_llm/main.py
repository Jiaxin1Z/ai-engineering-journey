import asyncio
import time

from .config import ModelConfig
from .manager import ModelManager
from .models import GPT, DeepSeek, Qwen


async def main() -> None:
    manager = ModelManager()
    manager.register(DeepSeek(ModelConfig(name="DeepSeek", delay=2)))
    manager.register(GPT(ModelConfig(name="GPT", delay=3)))
    manager.register(Qwen(ModelConfig(name="Qwen", delay=4)))

    print("========== 模型管理系统（本地模拟）==========")
    print("已注册模型：" + "、".join(manager.models))
    message = input("请输入问题：").strip()
    if not message:
        print("问题为空，未调用模型。")
        return

    start = time.perf_counter()
    replies = await manager.chat_all(message)
    elapsed = time.perf_counter() - start

    if not replies:
        print("没有启用的模型。")
        return
    for reply in replies:
        print(reply)
    print(f"全部模型调用完成，总耗时：{elapsed:.3f} 秒")


if __name__ == "__main__":
    asyncio.run(main())
