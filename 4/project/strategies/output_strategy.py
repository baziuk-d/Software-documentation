from abc import ABC, abstractmethod

# абстрактний клас, який задає "правила гри" для всіх стратегій виводу
class OutputStrategy(ABC):

    # обов'язковий метод, який має бути реалізований у нащадках
    @abstractmethod
    def output(self, data):
        pass