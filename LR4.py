class Animals:
    """Базовый класс, Животные"""
    def __init__(self, name: str, size: float):
        """Инициализация животного.
        :param name: вид животного
        :param size: размер с см"""
        self._name = name #непубличный атрибут, вид животного не меняется
        self._size = size  #непубличный атрибут, размер животного не меняется

    def get_name(self) -> str:
        """Возвращает вид животного"""
        return self._name

    def get_size(self) -> float:
        """Возвращает размер животного"""
        return self._size
    def describe(self) -> str:
        """Описание животного"""
        return f"Животное {self._name}, размер {self._size} см"
    def sound(self) -> str:
        """ Звук, который животное издает """
        return "Издаёт некий звук"

    def __str__(self) -> str:
        """Читаемое представление для пользователя"""
        return self.describe()

    def __repr__(self) -> str:
        """Читаемое представление для разработчика """
        return f"{self.__class__.__name__}(name={self._name!r}, size={self._size!r})"
class Sharks(Animals):
    """Дочерний класс животных, Акулы"""

    def __init__(self, name: str = "акула", size: float = 100):
        """Инициализация акулы"""
        super().__init__(name, size)
    def sound(self) -> str:
        """Перегрузка sound() для акулы, они издают свой звук"""
        return "Буль-буль..."
    def danger(self) -> bool:
        """ Узнаем, опасна ли акула для человека. Если она больше 300 см, то опасна
        """
        return self._size > 300

    def __str__(self) -> str:
        """Перегруженное представление для пользователя """
        return f"Акула (вид: {self._name}), размер {self._size} см"

    def __repr__(self) -> str:
        """Перегруженное представление для разработчика"""
        return f"Sharks(name={self._name!r}, size={self._size!r})"

class Cats(Animals):
    """Дочерний класс животных, Кошки"""

    def __init__(self, name: str = "кошка", size: float = 70, home: bool = True):
        """Инициализация кошки.
        :param name: вид кошки (по умолчанию "кошка")
        :param size: размер кошки в см
        :param home: наличие дома (True - есть дом, False - нету)
        """
        super().__init__(name, size)
        self._home = home #непубличный атрибут, наличие дома или отсутсвие тут не изменяется

    def get_home(self) -> bool:
        """Показывает, есть ли у кошки дом"""
        return self._home
    def sound(self) -> str:
        """Перегрузка sound() для кошки на "Мяу" """
        return "Мяу!"
    def cuteness(self) -> str:
        """Узнаем милая ли кошка в зависимости от размера.
        Если особь меньше 25 см - "очень мимимишная особь", иначе - "мимимишная особь".
        """
        if self._size < 25:
            return "очень мимимишная особь"
        else:
            return "мимимишная особь"

    def __str__(self) -> str:
        """Перегруженное представление для пользователя """

        home_status = "есть дом" if self._home else "нет дома"
        return f"Кошка (вид: {self._name}), размер {self._size} см, {home_status}"

    def __repr__(self) -> str:
        """Перегруженное представление для разработчика """
        return f"Cats(name={self._name!r}, size={self._size!r}, home={self._home!r})"

if __name__ == "__main__":
    shark = Sharks("тигровая акула", 378)
    cat = Cats("домашняя кошка", 21, True)

    print("Акула")
    print(shark)
    print(shark.sound())
    print(f"Опасна? {shark.danger()}")
    print(repr(shark))
    print()

    print("Кошка")
    print(cat)
    print(cat.sound())
    print(f"Уровень милоты: {cat.cuteness()}")
    print(repr(cat))
    print()
    pass
