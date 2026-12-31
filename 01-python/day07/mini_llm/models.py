import asyncio
from .base import ChatModel
from .decorators import timer

class DeepSeek(ChatModel):

    @timer
    async def chat(self, message: str) -> str:
        self.messages.append(message)

        print(f"{self.config.name} 开始回答")

        await asyncio.sleep(self.config.delay)

        return f"{self.config.name}回复：{message}"


class GPT(ChatModel):

    @timer
    async def chat(self, message: str) -> str:
        self.messages.append(message)

        print(f"{self.config.name} 开始回答")

        await asyncio.sleep(self.config.delay)

        return f"{self.config.name}回复：{message}"


class Qwen(ChatModel):

    @timer
    async def chat(self, message: str) -> str:
        self.messages.append(message)

        print(f"{self.config.name} 开始回答")

        await asyncio.sleep(self.config.delay)

        return f"{self.config.name}回复：{message}"