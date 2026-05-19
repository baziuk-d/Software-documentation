from strategies.output_strategy import OutputStrategy
import redis
import json

# реалізація стратегії для збереження даних у NoSQL базу Redis
class RedisStrategy(OutputStrategy):

    def __init__(self, config):
        # ініціалізуємо підключення до сервера Redis за допомогою конфігу
        self.redis_client = redis.Redis(
            host=config["host"],
            port=config["port"],
            db=config["db"],
            decode_responses=True
        )

    def output(self, data):
        print("Saving data to Redis...")

        # проходимо по кожному рядку і зберігаємо його як окремий ключ
        for i, row in enumerate(data):
            key = f"user:{i}" # створюємо унікальний ключ для кожного запису
            # зберігаємо дані, конвертуючи їх у JSON-рядок
            self.redis_client.set(key, json.dumps(row))

        print(f"Saved {len(data)} records to Redis")