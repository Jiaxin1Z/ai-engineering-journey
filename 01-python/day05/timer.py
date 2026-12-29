from functools import wraps

import time


def timer(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()

        result = func(*args, **kwargs)

        end = time.perf_counter()

        print(f"函数执行耗时：{end - start:.3f}秒")

        return result

    return wrapper


@timer
def chat(model_name: str, message: str) -> str:
    time.sleep(2)
    return f"{model_name}回复：{message}"


if __name__ == "__main__":
    result = chat("DeepSeek", message="你好")
    print(result)
    print(chat.__name__)
