
from module_a import call_func

def test_call():
    try:
        result = call_func()
        print(f"Результат: {result}")
    except Exception as e:
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    test_call()
