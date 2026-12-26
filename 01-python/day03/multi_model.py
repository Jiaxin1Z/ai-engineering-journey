from abc import ABC, abstractmethod

class ChatModel(ABC):
    def __init__(self, name, temperature=0.7, messages=None):
        self.name = name
        self.temperature = temperature
        self.messages = [] if messages is None else list(messages)

    def show_history(self):
        print(self.messages)

    def clear_history(self):
        self.messages = []

    @abstractmethod
    def chat(self, message):
        self.messages.append(message)


class DeepSeek(ChatModel):
    def chat(self, message):
        super().chat(message)
        print(f"DeepSeek回复：{message}")


class GPT(ChatModel):
    def chat(self, message):
        super().chat(message)
        print(f"GPT回复：{message}")


def ask(model, message):
    model.chat(message)


if __name__ == "__main__":
    model1 = DeepSeek("DeepSeek")
    model2 = GPT("GPT", 0.3)

    models = [model1, model2]

    for model in models:
        ask(model, "你好")

    model1.show_history()
    model2.show_history()
