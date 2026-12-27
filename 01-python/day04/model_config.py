from pydantic import BaseModel, Field


class ModelConfig(BaseModel):
    name: str = Field(..., description="模型名称")
    temperature: float = Field(0.7, ge=0, le=2)
    max_tokens: int = Field(2048, gt=0)
    stream: bool = Field(True, description="是否流式输出")
    description: str | None = Field(None, description="模型描述")


class ChatModel:
    def __init__(self, config: ModelConfig) -> None:
        self.config = config
        self.messages: list[str] = []

    def show_config(self) -> None:
        print(f"模型名称：{self.config.name}")
        print(f"温度：{self.config.temperature}")
        print(f"最大Token数：{self.config.max_tokens}")
        print(f"流式输出：{self.config.stream}")
        print(f"模型描述：{self.config.description}")

    def chat(self, message: str) -> None:
        self.messages.append(message)
        print(f"{self.config.name}回复：{message}")


if __name__ == "__main__":
    config_data = {
        "name": "DeepSeek",
        "temperature": "0.8",
        "max_tokens": 4096
    }

    config = ModelConfig(**config_data)

    model = ChatModel(config)

    model.show_config()
    model.chat("你好")
