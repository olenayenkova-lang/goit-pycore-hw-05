def caching_fibonacci():
    # Кеш для збереження обчислених значень
    cache = {}

    def fibonacci(n):
        """
        Обчислює n-е число Фібоначчі з використанням кешування.
        """

        # Базові випадки
        if n <= 0:
            return 0
        if n == 1:
            return 1

        # Якщо значення вже є в кеші — повертаємо його
        if n in cache:
            return cache[n]

        # Рекурсивне обчислення та збереження в кеш
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)

        return cache[n]

    # Повертаємо внутрішню функцію
    return fibonacci


# Отримуємо функцію fibonacci
fib = caching_fibonacci()

# Приклади використання
print(fib(10))  # 55
print(fib(15))  # 610