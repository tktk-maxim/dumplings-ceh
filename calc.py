"""Часть 2. Расчёт производительности линий и количества оборудования."""

import math


def calc_machines(
    Q_sut: float,
    t: float,
    a_t: float,
    p_pa: float,
    p_tm: float,
    p_k: float,
) -> dict:
    """Рассчитывает количество оборудования для линии пельменей.

    Параметры:
        Q_sut: суточная выработка, т
        t:     продолжительность смены, ч
        a_t:   массовая доля теста, %
        p_pa:  производительность пельменного автомата, т/ч
        p_tm:  производительность тестомесильной машины, т/ч
        p_k:   производительность куттера, т/ч

    Возвращает словарь с промежуточными и итоговыми значениями.
    """
    # Производительность линии пельменей
    P_tlp = Q_sut / (2 * t)

    # Пельменные автоматы
    n_pa_raw = P_tlp / p_pa
    n_pa = math.ceil(n_pa_raw)

    # Линия теста
    P_tlt = a_t * P_tlp / 100
    n_tm_raw = P_tlt / p_tm
    n_tm = math.ceil(n_tm_raw)

    # Линия фарша
    a_f = 100 - a_t
    P_tlf = a_f * P_tlp / 100
    n_k_raw = P_tlf / p_k
    n_k = math.ceil(n_k_raw)

    return {
        "P_tlp": P_tlp,
        "n_pa_raw": n_pa_raw,
        "n_pa": n_pa,
        "P_tlt": P_tlt,
        "n_tm_raw": n_tm_raw,
        "n_tm": n_tm,
        "a_f": a_f,
        "P_tlf": P_tlf,
        "n_k_raw": n_k_raw,
        "n_k": n_k,
    }
