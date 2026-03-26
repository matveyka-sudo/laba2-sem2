from datetime import datetime

from src.generator import Generator
from src.models import Task
def main() -> None:
    """
    Обязательнная составляющая программ, которые сдаются. Является точкой входа в приложение
    :return: Данная функция ничего не возвращает
    """
    generator = Generator()
    for task in generator.generator():
        print(task)

if __name__ == "__main__":
    main()
