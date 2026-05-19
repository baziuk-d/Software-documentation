import csv

class CsvReader:
    # метод для читання даних з csv файлу
    def read(self, path):
        data = []
        # відкриваємо файл на читанння з правильним кодуванням
        with open(path, newline='', encoding="utf-8") as file:
            # використовуємо DictReader щоб кожен рядок став словником
            reader = csv.DictReader(file)
            for row in reader:
                data.append(row) # додаємо кожен рядок у список
        return data