# random-scripts

Небольшая коллекция скриптов-генераторов случайных данных.

## Скрипты

- `scripts/fake_uptime.py` — правдоподобный вывод `uptime`, даже если ПК только что включили
- `scripts/passgen.py` — генератор паролей (буквы, цифры, hex)
- `scripts/ascii_faces.py` — случайное ascii-лицо

## Запуск

```bash
python scripts/fake_uptime.py
python scripts/passgen.py
python scripts/ascii_faces.py
```

Общие генераторы живут в `common/randoms.py` и принимают опциональный seed.

## Тесты

```bash
python -m unittest discover -s tests -t .
```