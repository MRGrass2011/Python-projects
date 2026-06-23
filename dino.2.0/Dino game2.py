import pygame
import sys
import random
import os

# Инициализация Pygame
pygame.init()

# Настройки экрана
screen_width = 800
screen_height = 400
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Динозаврик: Выполнение ДЗ")

# Цвета
WHITE = (255, 255, 255)
GREEN_BG = (200, 245, 200) # Светло-зеленый фон для счета >= 100
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)     # Текст
RED = (255, 50, 50)        # Для Game Over

# Часы и FPS
clock = pygame.time.Clock()
FPS = 60  

# Глобальные счетчики
jump_count = 0
score = 0
game_over = False

# --- ПОДГРУЗКА ИЗОБРАЖЕНИЙ ПО РЕАЛЬНОМУ ПУТИ ---
# Скрипт автоматически определит, что он запущен из папки на Рабочем столе
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

try:
    # Загружаем файлы, используя твои точные названия из свойств файлов
    dino_img = pygame.image.load(os.path.join(BASE_DIR, "dino.png")).convert_alpha()
    cactus_img = pygame.image.load(os.path.join(BASE_DIR, "cactus.png")).convert_alpha()
    bird_img = pygame.image.load(os.path.join(BASE_DIR, "bird.png")).convert_alpha()
    
    # Масштабируем картинки под размеры игры
    dino_img = pygame.transform.scale(dino_img, (40, 40))
    dino_duck_img = pygame.transform.scale(dino_img, (40, 20)) # Сплющенный для приседания
    cactus_img = pygame.transform.scale(cactus_img, (25, 40))
    bird_img = pygame.transform.scale(bird_img, (40, 25))
    
except pygame.error as e:
    print(f"Ошибка загрузки картинок: {e}")
    print(f"Убедись, что файлы dino.png, cactus.png и bird.png лежат в: {BASE_DIR}")
    pygame.quit()
    sys.exit()


class Dino:
    def __init__(self):
        self.normal_width = 40
        self.normal_height = 40
        self.duck_height = 20  
        
        self.width = self.normal_width
        self.height = self.normal_height
        
        self.x = 50
        self.start_y = 300
        self.y = self.start_y
        
        self.is_jumping = False
        self.is_ducking = False  
        self.jump_speed = 15
        self.gravity = 1
        self.current_image = dino_img

    def draw(self, screen):
        screen.blit(self.current_image, (self.x, int(self.y)))

    def start_jump(self):
        global jump_count
        if not self.is_jumping and not self.is_ducking:
            self.is_jumping = True
            self.velocity = self.jump_speed
            
            # ЗАДАНИЕ 3: Считаем прыжок и выводим в консоль
            jump_count += 1
            print(f"Количество прыжков: {jump_count}")

    def duck(self, is_pressing_down):
        if self.is_jumping:
            return  
            
        if is_pressing_down:
            self.is_ducking = True
            self.height = self.duck_height
            self.y = self.start_y + (self.normal_height - self.duck_height)
            self.current_image = dino_duck_img
        else:
            self.is_ducking = False
            self.height = self.normal_height
            self.y = self.start_y
            self.current_image = dino_img

    def update(self):
        if self.is_jumping:
            self.y -= self.velocity
            self.velocity -= self.gravity

            if self.y >= self.start_y:
                self.y = self.start_y
                self.is_jumping = False

    def reset(self):
        self.width = self.normal_width
        self.height = self.normal_height
        self.y = self.start_y
        self.is_jumping = False
        self.is_ducking = False
        self.current_image = dino_img


# Создаем динозавра
dino = Dino()

# --- ПЕРЕМЕННЫЕ ПРЕПЯТСТВИЙ ---
obs_type = "cactus"  
obs_x = 800
obs_y = 300
obs_width = 25
obs_height = 40
obs_speed = 7
obs_current_img = cactus_img

def spawn_obstacle():
    global obs_type, obs_x, obs_y, obs_width, obs_height, obs_speed, obs_current_img
    obs_x = 800 + random.randint(0, 200)
    obs_type = random.choice(["cactus", "bird"])
    
    # ЗАДАНИЕ 1: Разные размеры и уникальная скорость
    if obs_type == "cactus":
        obs_width = 25
        obs_height = 40
        obs_y = 340 - obs_height  
        obs_current_img = cactus_img
        obs_speed = random.randint(6, 8)   # Уникальная скорость кактуса
    else:  # Птеродактиль (bird)
        obs_width = 40
        obs_height = 25
        obs_y = 275                # Летит низко (надо приседать)
        obs_current_img = bird_img
        obs_speed = random.randint(9, 11)  # Птица летит быстрее!

def display_text(text, size, color, x, y):
    font = pygame.font.SysFont(None, size)
    rendered_text = font.render(text, True, color)
    screen.blit(rendered_text, (x, y))

def reset_game():
    global score, game_over
    score = 0
    dino.reset()
    spawn_obstacle()
    game_over = False

# Спавним первое препятствие
spawn_obstacle()

running = True
while running:
    # ЗАДАНИЕ 2: Меняем фон на зеленый при достижении 100 очков
    if score >= 100:
        screen.fill(GREEN_BG)
    else:
        screen.fill(WHITE)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    
    if not game_over:
        # Управление
        if keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]:
            dino.start_jump()
            
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            dino.duck(True)
        else:
            dino.duck(False)
            
        # Обновление позиций
        dino.update()
        obs_x -= obs_speed
        
        # Хитбоксы для столкновений
        dino_rect = pygame.Rect(dino.x, dino.y, dino.width, dino.height)
        obs_rect = pygame.Rect(obs_x, obs_y, obs_width, obs_height)
        
        if dino_rect.colliderect(obs_rect):
            game_over = True

        # Проверка набора очков
        if obs_x + obs_width < dino.x:
            score += 1
            spawn_obstacle()
            
    else:
        if keys[pygame.K_SPACE]:
            reset_game() 

    # Отрисовка земли
    pygame.draw.line(screen, BLACK, (0, 340), (screen_width, 340), 2)

    # Отрисовка объектов графики
    dino.draw(screen)
    screen.blit(obs_current_img, (obs_x, obs_y))
        
    # Вывод счета
    display_score_text = f"Score: {score}"
    display_text(display_score_text, 30, BLACK, 10, 10)
    
    if game_over:
        display_text("GAME OVER", 60, RED, 260, 150)
        display_text("Press SPACE to Restart", 36, GRAY, 265, 210)
    
    pygame.display.update()
    clock.tick(FPS)

pygame.quit()
sys.exit()