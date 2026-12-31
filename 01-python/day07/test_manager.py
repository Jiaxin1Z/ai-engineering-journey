import asyncio
import unittest

from mini_llm.base import ChatModel
from mini_llm.config import ModelConfig
from mini_llm.manager import ModelManager
from mini_llm.models import GPT, DeepSeek


class ManagerTests(unittest.IsolatedAsyncioTestCase):
    async def test_lookup_and_history(self):
        manager = ModelManager()
        a = DeepSeek(ModelConfig(name="DeepSeek", delay=0))
        b = GPT(ModelConfig(name="GPT", delay=0))
        manager.register(a)
        manager.register(b)
        self.assertIs(manager.get_model("GPT"), b)
        self.assertIsNone(manager.get_model("unknown"))
        replies = await manager.chat_all("你好")
        self.assertEqual(replies, ["DeepSeek回复：你好", "GPT回复：你好"])
        a.clear_history()
        self.assertEqual(a.messages, [])
        self.assertEqual(b.messages, ["你好"])

    async def test_skip_disabled(self):
        manager = ModelManager()
        self.assertEqual(await manager.chat_all("A"), [])
        off = GPT(ModelConfig(name="GPT", enabled=False))
        manager.register(off)
        self.assertEqual(await manager.chat_all("B"), [])
        manager.register(DeepSeek(ModelConfig(name="DeepSeek", delay=0)))
        self.assertEqual(await manager.chat_all("C"), ["DeepSeek回复：C"])
        self.assertEqual(off.messages, [])

    async def test_concurrency_and_order(self):
        # 第一个模型必须等第二个启动才能返回，顺序执行会超时。
        ready = asyncio.Event()

        class First(ChatModel):
            async def chat(self, message: str) -> str:
                await ready.wait()
                return "first"

        class Second(ChatModel):
            async def chat(self, message: str) -> str:
                ready.set()
                return "second"

        manager = ModelManager()
        manager.register(First(ModelConfig(name="A")))
        manager.register(Second(ModelConfig(name="B")))
        replies = await asyncio.wait_for(manager.chat_all("test"), timeout=2)
        self.assertEqual(replies, ["first", "second"])
