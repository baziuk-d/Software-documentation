from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, Float, DateTime

# базовий клас від якого наслідуються всі таблиці бази даних
Base = declarative_base()

# модель таблиці в базі даних (як вона виглядає в sqlite)
class FinancialRecord(Base):
    __tablename__ = "financial_records"

    id = Column(Integer, primary_key=True) # унікальний номер запису
    symbol = Column(String)                # назва тикера (напр. EUr/USD)
    price = Column(Float)                  # ціна (число з комою)
    timestamp = Column(DateTime)           # час коли був зафіксований курс


# простий клас для зручного виводу даних у консоль чи на екран
class CurrencyRate:
    def __init__(self, pair, price, timestamp):
        self.pair = pair
        self.price = price
        self.timestamp = timestamp

    # метод який красиво форматує обєкт у рядок для print()
    def __str__(self):
        return f"{self.pair} = {self.price} ({self.timestamp})"