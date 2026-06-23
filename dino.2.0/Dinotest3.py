import pygame
import sys
import random
import os

# Инициализация Pygame и микшера звуков
pygame.init()
pygame.mixer.init()

# Настройки экрана
screen_width = 800
screen_height = 400
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Динозаврик со звуками и музыкой")

# Цвета
WHITE = (255, 255, 255)
GREEN_BG = (200, 245, 200) 
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)     
RED = (255, 50, 50)        

# Часы и FPS
clock = pygame.time.Clock()
FPS = 120

# Глобальные счетчики
jump_count = 0
score = 0
game_over = False

# Пути к твоим папкам
IMAGES_DIR = r"C:\Users\пк\Desktop\projecti\dino.2.0"
SOUNDS_DIR = r"C:\Users\пк\Downloads"

try:
    # --- ИСПРАВЛЕННЫЕ ИМЕНА ФАЙЛОВ КАРТИНОК (в точности как в папке) ---
    dino_img = pygame.image.load(os.path.join(IMAGES_DIR, "dino.png")).convert_alpha()
    cactus_img = pygame.image.load(os.path.join(IMAGES_DIR, "cactus.png")).convert_alpha()
    bird_img = pygame.image.load(os.path.join(IMAGES_DIR, "bird.png")).convert_alpha()
    
    # Размеры объектов
    dino_width, dino_height = 80, 80
    duck_width, duck_height = 80, 40
    
    dino_img = pygame.transform.scale(dino_img, (dino_width, dino_height))
    dino_duck_img = pygame.transform.scale(dino_img, (duck_width, duck_height)) 
    cactus_img = pygame.transform.scale(cactus_img, (35, 55)) 
    bird_img = pygame.transform.scale(bird_img, (80, 50))
    
    # Загрузка твоих звуков из Загрузок
    pygame.mixer.music.load(os.path.join(SOUNDS_DIR, "leberch-ambient-electronics-524300.mp3"))
    pygame.mixer.music.set_volume(0.4) 
    pygame.mixer.music.play(-1) # Бесконечный повтор эмбиента

    fail_sound = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "spongebob-fail.mp3"))
    fail_sound.set_volume(0.7) 
    
except pygame.error as e:
    print(f"Ошибка загрузки файлов: {e}")
    print("Проверь точные имена файлов в папках картинок и звуков!")
    pygame.quit()
    sys.exit()


class Dino:
    def __init__(self):
        self.normal_width = dino_width
        self.normal_height = dino_height
        self.duck_height = duck_height  
        self.width = self.normal_width
        self.height = self.normal_height
        self.x = 60
        self.start_y = 260  
        self.y = self.start_y
        self.is_jumping = False
        self.is_ducking = False  
        self.jump_speed = 0
        self.gravity = 750  
        self.current_image = dino_img

    def draw(self, screen):
        screen.blit(self.current_image, (self.x, int(self.y)))

    def start_jump(self):
        global jump_count
        if not self.is_jumping and not self.is_ducking:
            self.is_jumping = True
            self.jump_speed = -400  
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

    def update(self, dt):
        if self.is_jumping:
            self.jump_speed += self.gravity * dt
            self.y += self.jump_speed * dt
            if self.y >= self.start_y:
                self.y = self.start_y
                self.is_jumping = False
                self.jump_speed = 0

    def reset(self):
        self.width = self.normal_width
        self.height = self.normal_height
        self.y = self.start_y
        self.is_jumping = False
        self.is_ducking = False
        self.jump_speed = 0
        self.current_image = dino_img


class Obstacle:
    def __init__(self, obs_type, base_speed):
        self.type = obs_type  
        if self.type == "cactus":
            self.width = 35
            self.height = 55
            self.y = 340 - self.height  
            self.image = cactus_img
            self.bonus_speed = 0        
        else: 
            self.width = 80
            self.height = 50
            self.y = 240                
            self.image = bird_img
            self.bonus_speed = 70       
        self.x = screen_width + random.randint(0, 300) 
        self.base_speed = base_speed
        self.passed = False

    def draw(self, screen):
        screen.blit(self.image, (int(self.x), self.y))

    def move(self, dt, current_speed):
        self.x -= (current_speed + self.bonus_speed) * dt


def display_text(text, size, color, x, y):
    font = pygame.font.SysFont(None, size)
    rendered_text = font.render(text, True, color)
    screen.blit(rendered_text, (x, y))


def reset_game():
    global score, game_speed, obstacles, game_over
    score = 0
    game_speed = 350.0  
    dino.reset()
    obstacles = [Obstacle("cactus", game_speed)]
    game_over = False
    
    # Музыка начинает играть заново при перезапуске игры
    if not pygame.mixer.music.get_busy():
        pygame.mixer.music.play(-1)


dino = Dino()
obstacles = []
score = 0
game_speed = 350.0
game_over = False
running = True

reset_game()

# --- ГЛАВНЫЙ ЦИКЛ ИГРЫ ---
while running:
    dt = clock.tick(FPS) / 1000.0
    
    if score >= 100:
        screen.fill(GREEN_BG)
    else:
        screen.fill(WHITE)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    
    if not game_over:
        if keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]:
            dino.start_jump()
            
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            dino.duck(True)
        else:
            dino.duck(False)
            
        dino.update(dt)
        current_speed = game_speed + (score // 5) * 40
        
        for obstacle in obstacles[:]:
            obstacle.move(dt, current_speed)
            
            # Проверка столкновений
            if (dino.x < obstacle.x + obstacle.width and
                dino.x + dino.width > obstacle.x and
                dino.y < obstacle.y + obstacle.height and
                dino.y + dino.height > obstacle.y):
                
                game_over = True
                pygame.mixer.music.stop() # Останавливаем спокойную музыку
                fail_sound.play()         # Включаем Спанч Боба

            if obstacle.x + obstacle.width < dino.x and not obstacle.passed:
                score += 1
                obstacle.passed = True
                
            if obstacle.x < -obstacle.width:
                obstacles.remove(obstacle)
        
        if len(obstacles) == 0:
            next_type = random.choice(["cactus", "bird"])
            obstacles.append(Obstacle(next_type, game_speed))
            
    else:
        if keys[pygame.K_SPACE]:
            reset_game() 

    # Отрисовка земли
    pygame.draw.line(screen, BLACK, (0, 340), (screen_width, 340), 3)

    dino.draw(screen)
    for obstacle in obstacles:
        obstacle.draw(screen)
        
    speed_kmh = int((game_speed + (score // 5) * 40) / 10)
    display_score_text = f"Score: {score}  |  Детектор скорости: {speed_kmh} км/ч"
    display_text(display_score_text, 30, BLACK, 10, 10)
    
    if game_over:
        display_text("GAME OVER", 60, RED, 260, 150)
        display_text("Press SPACE to Restart", 36, GRAY, 265, 210)
    
    pygame.display.update()

pygame.quit()
sys.exit()



