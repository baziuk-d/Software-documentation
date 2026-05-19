from models import CurrencyRate

class FinancialService:
    # через dependency injection закидуємо репозиторій для роботи з даними
    def __init__(self, repo):
        self.repo = repo  

    # читаємо дані з файлика і сейвимо в базу
    def import_data(self, path):
        records = self.repo.load_from_csv(path)
        self.repo.save(records)

    # вручну додаємо ціну для конкретної пари
    def add_manual_rate(self, pair, price):
        from datetime import datetime
        from models import FinancialRecord

        # створюємо обєкт запису з поточним часом
        record = FinancialRecord(
            symbol=pair,
            price=price,
            timestamp=datetime.now()
        )

        self.repo.save([record])

    # дістаємо історію курсів і фільтруємо по парі
    def get_currency_rates(self, pair):
        data = self.repo.get_all()

        # перекидаємо дані в модель і беремо тільки топ 5
        result = [
            CurrencyRate(r.symbol, r.price, r.timestamp)
            for r in data
            if r.symbol == pair
        ]

        return result[:5]