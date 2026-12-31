import asyncio

from .base import ChatModel


class ModelManager:

    def __init__(self) -> None:
        self.models: dict[str, ChatModel] = {}

    def register(self, model: ChatModel) -> None:
        name = model.config.name
        self.models[name] = model

    def get_model(self, name: str) -> ChatModel | None:
        return self.models.get(name)

    async def chat_all(self, message: str) -> list[str]:
        """并发调用已启用的模型，按注册顺序返回回复。"""
        tasks = []
        for model in self.models.values():
            if not model.config.enabled:
                continue

            # 先收集协程。若在这里 await，就要等上一个模型回复后才能调用下一个。
            tasks.append(model.chat(message))

        return await asyncio.gather(*tasks)
