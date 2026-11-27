"""Пример вычисления статистики чисел без внешних зависимостей."""

import argparse
from statistics import mean


def summarize(numbers: list[float]) -> dict[str, float]:
    if not numbers:
        raise ValueError("Список чисел не должен быть пустым")
    return {"min": min(numbers), "max": max(numbers), "mean": mean(numbers)}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("numbers", nargs="+", type=float)
    args = parser.parse_args()
    for key, value in summarize(args.numbers).items():
        print(f"{key}: {value:g}")


if __name__ == "__main__":
    main()
