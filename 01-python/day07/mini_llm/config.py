from pydantic import BaseModel, Field


class ModelConfig(BaseModel):
    name: str = Field(..., min_length=1)
    temperature: float = Field(0.7, ge=0, le=2)
    max_tokens: int = Field(2048, gt=0)
    delay: float = Field(1.0, ge=0)
    enabled: bool = True


if __name__ == "__main__":
    config = ModelConfig(name="DeepSeek", delay=2)

    print(config.name)
    print(config.temperature)
    print(config.max_tokens)
    print(config.delay)
    print(config.enabled)
