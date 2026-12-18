"""Часть 1. Ввод исходных данных с проверкой."""


def _ask_positive(prompt: str) -> float:
    """Запрашивает число больше нуля, повторяет при ошибке."""
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("  Ошибка: введите число.")
            continue
        if value <= 0:
            print("  Ошибка: значение должно быть больше нуля.")
            continue
        return value


def _ask_percent(prompt: str) -> float:
    """Запрашивает процент, строго между 0 и 100."""
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("  Ошибка: введите число.")
            continue
        if not 0 < value < 100:
            print("  Ошибка: значение должно быть между 0 и 100.")
            continue
        return value


def read_input() -> tuple[float, float, float, float, float, float]:
    """Запрашивает исходные данные.

    Возвращает кортеж в порядке:
        (Q_sut, t, a_t, p_pa, p_tm, p_k)
    """
    print("Введите исходные данные:")
    q_sut = _ask_positive("  Суточная выработка Qсут, т: ")
    t = _ask_positive("  Продолжительность смены t, ч: ")
    a_t = _ask_percent("  Массовая доля теста aт, %: ")
    p_pa = _ask_positive("  Производительность пельменного автомата рпа, т/ч: ")
    p_tm = _ask_positive("  Производительность тестомесильной машины ртм, т/ч: ")
    p_k = _ask_positive("  Производительность куттера рк, т/ч: ")
    return q_sut, t, a_t, p_pa, p_tm, p_k


read_input()