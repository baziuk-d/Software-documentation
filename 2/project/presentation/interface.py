from abc import ABC, abstractmethod

# загальний інтерфейс для всіх екранів або вікон
class IView(ABC):

    @abstractmethod
    def display(self, data):
        pass