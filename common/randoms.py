"""Переиспользуемые генераторы случайных значений.

Все функции принимают опциональный seed: при одинаковом seed результат
воспроизводим, что удобно для тестов.
"""

import random
import string


def random_hex(length=8, seed=None):
    """Строка из length шестнадцатеричных цифр."""
    rng = random.Random(seed)
    return "".join(rng.choice(string.hexdigits[:16]) for _ in range(length))


def random_string(length=12, seed=None):
    """Строка из букв и цифр."""
    rng = random.Random(seed)
    pool = string.ascii_letters + string.digits
    return "".join(rng.choice(pool) for _ in range(length))


def random_ip(seed=None):
    """Правдоподобный IPv4-адрес."""
    rng = random.Random(seed)
    return ".".join(str(rng.randint(0, 255)) for _ in range(4))


def random_mac(seed=None):
    """Правдоподобный MAC-адрес."""
    rng = random.Random(seed)
    return ":".join(random_hex(2, seed=rng.randrange(0, 1000)) for _ in range(6))


def random_uptime(seed=None):
    """Случайное время работы системы: (дни, часы, минуты, секунды)."""
    rng = random.Random(seed)
    seconds = rng.randint(1, 86400 * 30)
    days, rem = divmod(seconds, 86400)
    hours, rem = divmod(rem, 3600)
    minutes, secs = divmod(rem, 60)
    return days, hours, minutes, secs


def random_face(seed=None):
    """Случайное ascii-выражение лица."""
    rng = random.Random(seed)
    faces = ["( ͡° ͜ʖ ͡°)", "¯\\_(ツ)_/¯", "o_O", ":-D", "(>_<)", "¬_¬"]
    return rng.choice(faces)