import asyncio
import time
from functools import wraps


async def chat(name: str, delay: float) -> str:
    print(f"模型 {name} 开始执行")
    await asyncio.sleep(delay)
    print(f"模型 {name} 执行完成")
    return f"模型 {name} 的结果"


def timer(func):
    @wraps(func)
    async def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = await func(*args, **kwargs)
        end = time.perf_counter()
        print(f"函数 {func.__name__} 执行耗时：{end - start:.3f}秒")
        return result

    return wrapper


@timer
async def sequential():
    print("顺序执行开始")
    result1 = await chat("DeepSeek", 2)
    result2 = await chat("GPT", 3)
    result3 = await chat("Qwen", 4)
    print(result1)
    print(result2)
    print(result3)
    print("顺序执行结束")


@timer
async def concurrent():
    print("并发执行开始")
    tasks = [
        asyncio.create_task(chat("DeepSeek", 2)),
        asyncio.create_task(chat("GPT", 3)),
        asyncio.create_task(chat("Qwen", 4)),
    ]
    results = await asyncio.gather(*tasks)
    for result in results:
        print(result)
    print("并发执行结束")


async def main():
    await sequential()
    await concurrent()


if __name__ == "__main__":
    asyncio.run(main())
