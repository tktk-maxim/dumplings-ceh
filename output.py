"""Часть 3. Вывод результатов расчёта на экран."""

WIDTH = 60


def print_results(data: dict) -> None:
    """Выводит результаты расчёта в читаемом виде.

    Ожидает словарь, который возвращает calc_machines().
    """
    line_double = "=" * WIDTH
    line_single = "-" * WIDTH

    print("\n" + line_double)
    print("РЕЗУЛЬТАТЫ РАСЧЁТА")
    print(line_double)

    print(f"Производительность линии пельменей Pтлп = {data['P_tlp']:.4f} т/ч")
    print(
        f"  Пельменные автоматы: n_па = {data['n_pa_raw']:.3f} "
        f"→ принимаем {data['n_pa']} шт."
    )
    print(line_single)

    print(f"Производительность линии теста Pтлт = {data['P_tlt']:.4f} т/ч")
    print(
        f"  Тестомесильные машины: n_тм = {data['n_tm_raw']:.3f} "
        f"→ принимаем {data['n_tm']} шт."
    )
    print(line_single)

    print(f"Массовая доля фарша aф = {data['a_f']:.2f} %")
    print(f"Производительность линии фарша Pтлф = {data['P_tlf']:.4f} т/ч")
    print(
        f"  Куттеры: n_к = {data['n_k_raw']:.3f} "
        f"→ принимаем {data['n_k']} шт."
    )
    print(line_double)
