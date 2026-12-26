class ChatModel:
    platform = "DB-GPT"

    def __init__(self, name, temperature=0.7):
        self.name = name
        self.temperature = temperature
        self.messages = []

    def chat(self, messages):
        self.messages.append(messages)

    def show_history(self):
        print(self.messages)

    def clear_history(self):
        self.messages = []


if __name__ == "__main__":
    model1 = ChatModel("DeepSeek")
    model2 = ChatModel("GPT", 0.3)

    model1.chat("你好")
    model1.chat("介绍一下Python")
    model2.chat("什么是AI")

    model1.show_history()
    model2.show_history()

    model1.clear_history()

    model1.show_history()
    model2.show_history()
