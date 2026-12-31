import time
from functools import wraps


def timer(func):

    @wraps(func)
    async def wrapper(*args, **kwargs):

        start = time.perf_counter()

        result = await func(*args, **kwargs)

        end = time.perf_counter()

        model = args[0]  # 调用 chat 的实例，也就是 self
        print(f"{model.config.name} 执行耗时：{end - start:.3f}秒")

        return result

    return wrapper
