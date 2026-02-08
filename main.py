class Smartphone:
    """
    Абстрактный класс, описывающий смартфон.

    Атрибуты:
        brand (str): Бренд производителя.
        storage_gb (int): Объем памяти в гигабайтах (≥ 1).
        battery_capacity (int): Емкость аккумулятора в mAh (≥ 1000).
    """

    def __init__(self, brand: str, storage_gb: int, battery_capacity: int):
        """
        Инициализирует смартфон.

        Args:
            brand: Бренд производителя
            storage_gb: Объем памяти в ГБ (≥ 1)
            battery_capacity: Емкость аккумулятора в mAh (≥ 1000)

        Raises:
            ValueError: Если память или емкость аккумулятора меньше минимальной

        Examples:
            >>> phone = Smartphone("Apple", 128, 3200)
            >>> phone.brand
            'Apple'
            >>> phone.storage_gb
            128

            >>> Smartphone("Test", 0, 2000)
            Traceback (most recent call last):
            ...
            ValueError: Объем памяти должен быть не менее 1 ГБ
        """
        if storage_gb < 1:
            raise ValueError("Объем памяти должен быть не менее 1 ГБ")
        if battery_capacity < 1000:
            raise ValueError("Емкость аккумулятора должна быть не менее 1000 mAh")

        self.brand = brand
        self.storage_gb = storage_gb
        self.battery_capacity = battery_capacity

    def estimate_battery_life(self, screen_on_hours: float) -> float:
        """
        Оценивает время работы от аккумулятора.

        Args:
            screen_on_hours: Количество часов с включенным экраном в день (≥ 0)

        Returns:
            float: Оценочное время работы в часах

        Raises:
            ValueError: Если screen_on_hours отрицательное

        Examples:
            >>> phone = Smartphone("Samsung", 256, 4000)
            >>> life = phone.estimate_battery_life(5.5)
            >>> life > 0
            True

            >>> phone.estimate_battery_life(-1)
            Traceback (most recent call last):
            ...
            ValueError: Время работы с экраном не может быть отрицательным
        """
        if screen_on_hours < 0:
            raise ValueError("Время работы с экраном не может быть отрицательным")
        # Пример использования атрибутов объекта
        return self.battery_capacity / (screen_on_hours * 100)  # Упрощенная формула

    def check_storage_sufficient(self, required_gb: int) -> bool:
        """
        Проверяет, достаточно ли памяти для установки приложения.

        Args:
            required_gb: Требуемый объем памяти в ГБ (≥ 0)

        Returns:
            bool: True если памяти достаточно, False если нет

        Raises:
            ValueError: Если required_gb отрицательный

        Examples:
            >>> phone = Smartphone("Xiaomi", 64, 5000)
            >>> phone.check_storage_sufficient(32)
            True
            >>> phone.check_storage_sufficient(100)
            False
        """
        if required_gb < 0:
            raise ValueError("Требуемый объем памяти не может быть отрицательным")
        return self.storage_gb >= required_gb


class Book:
    """
    Абстрактный класс, описывающий книгу.

    Атрибуты:
        title (str): Название книги.
        author (str): Автор книги.
        page_count (int): Количество страниц (≥ 1).
    """

    def __init__(self, title: str, author: str, page_count: int):
        """
        Инициализирует книгу.

        Args:
            title: Название книги
            author: Автор книги
            page_count: Количество страниц (≥ 1)

        Raises:
            ValueError: Если количество страниц меньше 1

        Examples:
            >>> book = Book("Война и мир", "Лев Толстой", 1225)
            >>> book.title
            'Война и мир'
            >>> book.page_count
            1225

            >>> Book("Тест", "Автор", 0)
            Traceback (most recent call last):
            ...
            ValueError: Книга должна содержать хотя бы 1 страницу
        """
        if page_count < 1:
            raise ValueError("Книга должна содержать хотя бы 1 страницу")

        self.title = title
        self.author = author
        self.page_count = page_count

    def estimate_reading_time(self, pages_per_hour: int) -> float:
        """
        Оценивает время прочтения книги.

        Args:
            pages_per_hour: Скорость чтения в страницах в час (≥ 1)

        Returns:
            float: Оценочное время чтения в часах

        Raises:
            ValueError: Если скорость чтения меньше 1 страницы в час

        Examples:
            >>> book = Book("Мастер и Маргарита", "Михаил Булгаков", 480)
            >>> time = book.estimate_reading_time(30)
            >>> time == 16.0
            True

            >>> book.estimate_reading_time(0)
            Traceback (most recent call last):
            ...
            ValueError: Скорость чтения должна быть не менее 1 страницы в час
        """
        if pages_per_hour < 1:
            raise ValueError("Скорость чтения должна быть не менее 1 страницы в час")
        return self.page_count / pages_per_hour

    def get_reading_progress(self, current_page: int) -> float:
        """
        Вычисляет процент прочтения книги.

        Args:
            current_page: Текущая страница (от 0 до page_count)

        Returns:
            float: Процент прочтения от 0.0 до 100.0

        Raises:
            ValueError: Если current_page вне допустимого диапазона

        Examples:
            >>> book = Book("1984", "Джордж Оруэлл", 328)
            >>> book.get_reading_progress(164)
            50.0
            >>> book.get_reading_progress(0)
            0.0

            >>> book.get_reading_progress(-1)
            Traceback (most recent call last):
            ...
            ValueError: Текущая страница должна быть от 0 до 328
        """
        if current_page < 0 or current_page > self.page_count:
            raise ValueError(f"Текущая страница должна быть от 0 до {self.page_count}")
        return (current_page / self.page_count) * 100.0


class BankAccount:
    """
    Абстрактный класс, описывающий банковский счет.

    Атрибуты:
        account_number (str): Номер счета.
        owner_name (str): Имя владельца счета.
        balance (float): Текущий баланс (может быть отрицательным для кредитных счетов).
    """

    def __init__(self, account_number: str, owner_name: str, balance: float = 0.0):
        """
        Инициализирует банковский счет.

        Args:
            account_number: Номер счета (непустая строка)
            owner_name: Имя владельца (непустая строка)
            balance: Начальный баланс

        Raises:
            ValueError: Если номер счета или имя владельца пустые

        Examples:
            >>> account = BankAccount("1234567890", "Иван Иванов", 1000.0)
            >>> account.account_number
            '1234567890'
            >>> account.balance
            1000.0

            >>> BankAccount("", "Имя", 100.0)
            Traceback (most recent call last):
            ...
            ValueError: Номер счета не может быть пустым
        """
        if not account_number:
            raise ValueError("Номер счета не может быть пустым")
        if not owner_name:
            raise ValueError("Имя владельца не может быть пустым")

        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance

    def deposit(self, amount: float) -> float:
        """
        Пополняет счет на указанную сумму.

        Args:
            amount: Сумма для пополнения (> 0)

        Returns:
            float: Новый баланс после пополнения

        Raises:
            ValueError: Если сумма пополнения не положительная

        Examples:
            >>> account = BankAccount("123", "Иван", 500.0)
            >>> account.deposit(100.0)
            600.0
            >>> account.balance
            600.0

            >>> account.deposit(-50.0)
            Traceback (most recent call last):
            ...
            ValueError: Сумма пополнения должна быть положительной
        """
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть положительной")
        self.balance += amount
        return self.balance

    def withdraw(self, amount: float) -> float:
        """
        Снимает деньги со счета.

        Args:
            amount: Сумма для снятия (> 0)

        Returns:
            float: Новый баланс после снятия

        Raises:
            ValueError: Если сумма снятия не положительная
            ValueError: Если недостаточно средств

        Examples:
            >>> account = BankAccount("456", "Петр", 1000.0)
            >>> account.withdraw(300.0)
            700.0

            >>> account.withdraw(800.0)
            Traceback (most recent call last):
            ...
            ValueError: Недостаточно средств на счете
        """
        if amount <= 0:
            raise ValueError("Сумма снятия должна быть положительной")
        if amount > self.balance:
            raise ValueError("Недостаточно средств на счете")
        self.balance -= amount
        return self.balance


if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=True)

    # Дополнительные тесты для проверки работы
    print("\n=== Тестирование класса Smartphone ===")
    try:
        phone1 = Smartphone("Apple", 256, 4000)
        print(f"Создан смартфон: {phone1.brand}, память: {phone1.storage_gb}GB")

        # Тестирование методов
        battery_life = phone1.estimate_battery_life(5.5)
        print(f"Оценочное время работы: {battery_life:.1f} часов")

        has_enough_storage = phone1.check_storage_sufficient(200)
        print(f"Достаточно ли памяти для 200GB: {has_enough_storage}")

    except ValueError as e:
        print(f"Ошибка: {e}")

    print("\n=== Тестирование класса Book ===")
    try:
        book1 = Book("Преступление и наказание", "Федор Достоевский", 672)
        print(f"Создана книга: '{book1.title}' автора {book1.author}")

        # Тестирование методов
        reading_time = book1.estimate_reading_time(30)
        print(f"Время прочтения при 30 стр/час: {reading_time:.1f} часов")

        progress = book1.get_reading_progress(336)
        print(f"Прогресс чтения на странице 336: {progress:.1f}%")

    except ValueError as e:
        print(f"Ошибка: {e}")

    print("\n=== Тестирование класса BankAccount ===")
    try:
        account1 = BankAccount("12345678", "Анна Петрова", 1500.0)
        print(f"Создан счет №{account1.account_number} для {account1.owner_name}")

        # Тестирование методов
        new_balance = account1.deposit(500.0)
        print(f"После пополнения 500: баланс = {new_balance:.2f}")

        new_balance = account1.withdraw(300.0)
        print(f"После снятия 300: баланс = {new_balance:.2f}")

    except ValueError as e:
        print(f"Ошибка: {e}")
