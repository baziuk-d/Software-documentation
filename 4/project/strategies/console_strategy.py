from strategies.output_strategy import OutputStrategy

# конкретна реалізація стратегії для виводу в консоль
class ConsoleStrategy(OutputStrategy):

    # метод виводу даних
    def output(self, data):
        print("\n=== OUTPUT TO CONSOLE ===")
        # проходимо по списку і друкуємо перші 10 рядків
        for row in data[:10]:
            print(row)