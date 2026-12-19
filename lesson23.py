class BudgetTracker:
    def __init__(self) -> None:
        self.expenses: list[float] = []
    def add_expense(self, value: float) -> None:
        self.expenses.append(value)
    def summary(self) -> tuple[int, float, float]:
        count = len(self.expenses)
        total = sum(self.expenses)
        avg = total / count if count else 0.0
        return count, total, avg
    def run(self) -> None:
        while True:
            raw = input('Расход (или "стоп"): ').strip().lower()
            if raw == "стоп":
                break
            try:
                self.add_expense(float(raw.replace(",", ".")))
            except ValueError:
                print('Ошибка: нужно число или "стоп".')
        count, total, avg = self.summary()
        if count == 0:
            print("вы не ввели ни одной траты.")
            return
        print(f"Всего трат: {count}") 
        print(f"Сумма: {total:g}")
        print(f"Средняя трата: {avg:.2f}")

if __name__ == "__main__":
    BudgetTracker().run()