def input_int(prompt: str) -> int:
    """Запросить у пользователя целое число с проверкой."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Ошибка: введите целое число.")
