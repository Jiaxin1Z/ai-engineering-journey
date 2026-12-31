from abc import ABC, abstractmethod
from .config import ModelConfig


class ChatModel(ABC):

    def __init__(self, config: ModelConfig) -> None:
        self.config = config
        self.messages: list[str] = []

    @abstractmethod
    async def chat(self, message: str) -> str:
        pass

    def show_history(self) -> None:
        print(self.messages)

    def clear_history(self) -> None:
        self.messages = []