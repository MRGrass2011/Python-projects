import pygame
import random
import sys

# Инициализация Pygame
pygame.init()

# Настройки окна и FPS
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 400
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Google Dino с собственными спрайтами")
clock = pygame.time.Clock()
fps = 60

# --- ПОДГОТОВКА ИЗОБРАЖЕНИЙ ---
try:
    # Загружаем твои PNG файлы с сохранением прозрачности
    dino_img = pygame.image.load("Dino.png").convert_alpha()
    cactus_img = pygame.image.load("Cactus.png").convert_alpha()
    pter_img = pygame.image.load("Pter.png").convert_alpha()
    
    # Масштабируем картинки под нужные размеры в игре
    dino_img = pygame.transform.scale(dino_img, (60, 60))
    cactus_img = pygame.transform.scale(cactus_img, (45, 65))
    pter_img = pygame.transform.scale(pter_img, (60, 40))
except pygame.error as e:
    print(f"Критическая ошибка: Не удалось найти или загрузить картинки!\n{e}")
    print("Убедись, что Dino.png, Cactus.png и Pter.png лежат в одной папке с кодом.")
    pygame.quit()
    sys.exit()

# --- КЛАССЫ ИГРОВЫХ ОБЪЕКТОВ ---

class Dinosaur:
    def __init__(self):
        self.x = 80
        self.y = 280  # Начальная высота на "земле"
        self.image = dino_img
        self.rect = self.image.get_rect(topleft=(self.x, self.y))
        
        # Настройки прыжка
        self.is_jumping = False
        self.jump_speed = 16
        self.gravity = 1
        self.velocity = self.jump_speed
        
        # ЗАДАНИЕ 3: Счетчик прыжков
        self.jump_count = 0

    def jump(self):
        if self.is_jumping:
            self.y -= self.velocity
            self.velocity -= self.gravity
            
            # Если вернулся на землю (уровень y = 280)
            if self.y >= 280:
                self.y = 280
                self.is_jumping = False
                self.velocity = self.jump_speed
            
            self.rect.topleft = (self.x, self.y)

    def draw(self, surface):
        surface.blit(self.image, self.rect)


class Obstacle:
    # ЗАДАНИЕ 1: Различные виды препятствий с уникальной скоростью и размером
    def __init__(self, type_str):
        self.type = type_str
        
        if self.type == "cactus":
            self.image = cactus_img
            self.x = SCREEN_WIDTH + random.randint(100, 300)
            self.y = 275  # Стоит на земле
            self.speed = random.randint(6, 9)  # Скорость кактуса
            
        elif self.type == "pter":
            self.image = pter_img
            self.x = SCREEN_WIDTH + random.randint(100, 300)
            # Птеродактиль летит на случайной высоте (высоко или низко)
            self.y = random.choice([160, 220])
            self.speed = random.randint(9, 12)  # Птеродактиль быстрее!

        self.rect = self.image.get_rect(topleft=(self.x, self.y))
        self.width = self.rect.width

    def update(self):
        self.x -= self.speed
        self.rect.topleft = (self.x, self.y)

    def draw(self, surface):
        surface.blit(self.image, self.rect)


# --- ФУНКЦИЯ ОТОБРАЖЕНИЯ СЧЕТА ---
def display_score(current_score, surface):
    font = pygame.font.SysFont("Arial", 24)
    score_text = font.render(f"Score: {current_score}", True, (0, 0, 0))
    surface.blit(score_text, (20, 20))


# --- ОСНОВНОЙ ИГРОВОЙ ЦИКЛ ---

dino = Dinosaur()
# Выбираем случайное стартовое препятствие
obstacle = Obstacle(random.choice(["cactus", "pter"]))

score = 0
running = True

while running:
    # ЗАДАНИЕ 2: Смена фона на зеленый, когда счет равен (или больше) 100
    if score >= 100:
        bg_color = (34, 139, 34)  # Зеленый цвет (Forest Green)
    else:
        bg_color = (240, 240, 240)  # Стандартный светло-серый фон

    screen.fill(bg_color)

    # Обработка событий (Обработка событий из твоего фото)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Управление персонажем через удержание/нажатие клавиш
    keys = pygame.key.get_pressed()
    if not dino.is_jumping:
        if keys[pygame.K_SPACE]:
            dino.is_jumping = True
            # ЗАДАНИЕ 3: Плюс к счетчику и вывод в консоль
            dino.jump_count += 1
            print(f"Количество прыжков: {dino.jump_count}")

    # Обновление позиций объектов
    dino.jump()
    obstacle.update()

    # Проверка: если препятствие полностью преодолело координату X динозавра
    # (Оригинальное условие подсчета очков с твоего фото)
    if obstacle.x + obstacle.width < dino.x:
        score += 1
        # Как только старое препятствие пройдено, мгновенно создаем новое случайное
        obstacle = Obstacle(random.choice(["cactus", "pter"]))

    # Отрисовка всех текстур на экран
    dino.draw(screen)
    obstacle.draw(screen)
    display_score(score, screen)

    pygame.display.update()
    clock.tick(fps)

pygame.quit()