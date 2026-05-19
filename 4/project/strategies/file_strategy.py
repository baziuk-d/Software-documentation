from strategies.output_strategy import OutputStrategy
import json

# реалізація стратегії для збереження даних у json-файл
class FileStrategy(OutputStrategy):

    def output(self, data):
        # створюємо або перезаписуємо файл output.json
        with open("output.json", "w", encoding="utf-8") as f:
            # конвертуємо список даних у формат json з відступами
            json.dump(data, f, indent=2, ensure_ascii=False)

        print("Saved to output.json")