class ChatModel:

    def __init__(self, name):
        self.name = name
        self.messages = []

    def chat(self, message):
        self.messages.append(message)


class DeepSeek(ChatModel):
    pass


class GPT(ChatModel):
    pass


model1 = DeepSeek("DeepSeek")
model2 = GPT("GPT")

model1.chat("你好")
model2.chat("Hello")

print(model1.name)
print(model2.name)

print(model1.messages)
print(model2.messages)

print(type(model1))
print(type(model2))