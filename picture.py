import pygame
import random

 
pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sprite Collision Game")
clock = pygame.time.Clock()

 
background_image = pygame.image.load("C:/Users/Programmer/Downloads/images (2).jpeg")
background_image = pygame.transform.scale(background_image, (WIDTH, HEIGHT))

collision_sound = pygame.mixer.Sound("C:/Users/Programmer/Downloads/wooden-ship-break-85277.mp3")
 
score = 0
font = pygame.font.SysFont(None, 36)
 
BLUE = (0, 0, 255)
RED = (255, 0, 0)

 
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((40, 40))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect()
        self.rect.center = (WIDTH // 2, HEIGHT // 2)
        self.speed = 5

    def update(self, keys):
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        if keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed

        self.rect.clamp_ip(screen.get_rect())

class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((30, 30))
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, WIDTH - 30)
        self.rect.y = random.randint(0, HEIGHT - 30)

 
all_sprites = pygame.sprite.Group()
enemies = pygame.sprite.Group()

 
player = Player()
all_sprites.add(player)

 
for _ in range(7):
    enemy = Enemy()
    enemies.add(enemy)
    all_sprites.add(enemy)
if enemy == 0:
    print("restart the game")
 
running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    player.update(keys)

   
    collided_enemies = pygame.sprite.spritecollide(player, enemies, dokill=True)
    if collided_enemies:
        collision_sound.play()
        score += len(collided_enemies)
 
    screen.blit(background_image, (0, 0))
    all_sprites.draw(screen)

    # Draw 
    score_text = font.render(f"Score: {score}", True, (0, 0, 0))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()

pygame.quit()
