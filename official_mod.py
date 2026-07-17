# ============================================================
#  ОФИЦИАЛЬНЫЙ МОД: "Тяжёлый крейсер" (враг 3-го типа)
#  Автор: Vlad Games
#
#  Этот мод добавляет нового врага - очень медленного,
#  но чрезвычайно живучего. Появляется наравне с врагами
#  1-го и 2-го типа, начиная с 1-го уровня игры.
#
#  Это пример того, как вообще пишутся моды для игры!
#  Хочешь сделать свой мод - открой этот файл, посмотри,
#  как всё устроено, и положи свой .py файл в папку mods.
# ============================================================

class Enemy3(Enemy):
    """Очень медленный, но супер прочный враг ("Тяжёлый крейсер")."""

    def __init__(self, level):
        super().__init__(level)
        self.width = 74
        self.height = 60
        self.x = random.randint(0, WIDTH - self.width)
        # очень медленный - почти не зависит от уровня
        self.speed = random.uniform(0.5, 0.8)
        self.hp = 8
        self.max_hp = 8

    def draw(self):
        # тёмный бронированный корпус
        pygame.draw.rect(
            screen, (60, 20, 20),
            (self.x, self.y, self.width, self.height),
            border_radius=10,
        )
        pygame.draw.rect(
            screen, (200, 40, 40),
            (self.x, self.y, self.width, self.height),
            width=3, border_radius=10,
        )
        # "шипы" по бокам
        pygame.draw.polygon(screen, (200, 40, 40), [
            (self.x, self.y + self.height // 2),
            (self.x - 14, self.y + self.height // 2 - 10),
            (self.x - 14, self.y + self.height // 2 + 10),
        ])
        pygame.draw.polygon(screen, (200, 40, 40), [
            (self.x + self.width, self.y + self.height // 2),
            (self.x + self.width + 14, self.y + self.height // 2 - 10),
            (self.x + self.width + 14, self.y + self.height // 2 + 10),
        ])
        # "глаз"
        pygame.draw.circle(
            screen, (255, 210, 60),
            (self.x + self.width // 2, self.y + self.height // 2), 10,
        )

        # полоска здоровья (крупная, т.к. HP много)
        bar_w = self.width
        hp_ratio = self.hp / self.max_hp
        pygame.draw.rect(screen, GRAY, (self.x, self.y - 10, bar_w, 6))
        pygame.draw.rect(screen, (255, 60, 60), (self.x, self.y - 10, int(bar_w * hp_ratio), 6))


# Регистрируем нового врага в игре:
#   weight=1     - появляется редко (для сравнения: обычный враг weight=5)
#   min_level=1  - может появиться с самого начала, наравне с 1 и 2 типом
#   score=100    - даёт много очков, ведь уничтожить его сложно
register_enemy(Enemy3, weight=1, min_level=1, score=100)
