import random
from datetime import datetime, timedelta

from data.repository import FinancialRepository
from business.service import FinancialService


# функція щоб набити файл рандомними даними для тесту
def generate_csv(path="data.csv", count=1000):
    pairs = ["USD/UAH", "EUR/USD", "GBP/USD", "BTC/USD"]

    with open(path, "w") as f:
        f.write("Symbol,Price,Timestamp\n")

        for _ in range(count):
            symbol = random.choice(pairs)
            price = round(random.uniform(20, 50000), 2)
            # робимо випадковий час у минулому
            time = datetime.now() - timedelta(minutes=random.randint(0, 10000))

            f.write(f"{symbol},{price},{time.isoformat()}\n")


def main():
    # створюємо тестовий файлик на 1000 записів
    generate_csv("data.csv", 1000)

    # ось тут працює di: створюємо репо і вкидуємо його в сервіс
    repo = FinancialRepository()
    service = FinancialService(repo)

    # перекидаємо дані з файлу в базу через наш сервіс
    service.import_data("data.csv")

    # додаємо записи руками (те що можна змінити під себе)
    service.add_manual_rate("USD/UAH", 41.75)
    service.add_manual_rate("EUR/UAH", 44.20)

    # виводимо результат у консоль щоб перевірити чи все ок
    print("=== USD/UAH RATES ===")

    rates = service.get_currency_rates("USD/UAH")

    for r in rates:
        print(r)


if __name__ == "__main__":
    main()