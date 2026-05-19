from abc import ABC, abstractmethod
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import csv

from models import Base, FinancialRecord

# абстрактний клас або інтерфейс щоб задати правила для всіх репозиторіїв
class IFinancialRepository(ABC):

    @abstractmethod
    def save(self, records):
        pass

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def load_from_csv(self, path):
        pass

# реальна реалізація репозиторію для роботи з sqlite
class FinancialRepository(IFinancialRepository):

    def __init__(self):
        # створюємо двигун бази і конектимося до файлика db
        engine = create_engine("sqlite:///finance.db")
        Base.metadata.create_all(engine)
        self.Session = sessionmaker(bind=engine)

    # метод для збереження списку обєктів у базу
    def save(self, records):
        session = self.Session()
        session.add_all(records) # додаємо все пачкою
        session.commit()         # підтверджуємо зміни
        session.close()

    # просто вигрібаємо всі записи які є в таблиці
    def get_all(self):
        session = self.Session()
        data = session.query(FinancialRecord).all()
        session.close()
        return data

    # парсимо csv файл і перетворюємо рядки в обєкти фінансових записів
    def load_from_csv(self, path):
        records = []

        with open(path, newline='') as file:
            reader = csv.DictReader(file)

            for row in reader:
                # створюємо екземпляр моделі з даних рядка
                record = FinancialRecord(
                    symbol=row["Symbol"],
                    price=float(row["Price"]),
                    timestamp=datetime.fromisoformat(row["Timestamp"])
                )
                records.append(record)

        return records