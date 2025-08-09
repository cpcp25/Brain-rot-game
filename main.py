import pygame, sys, os, random

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Italian Brain-Rot Rush")
clock = pygame.time.Clock()
FONT = pygame.font.SysFont(None, 40)

coins_total = 0
skins = {}
current_skin = None

def load_skin(name, filename):
    img = pygame.image.load(os.path.join("assets", filename)).convert_alpha()
    img = pygame.transform.scale(img, (64,64))
    skins[name] = img

# Load skins
load_skin("Ballerina Cappuccina", "ballerina.png")
load_skin("Tung Tung Sahur", "tung_tung.png")
load_skin("Tralalero Tralala", "tralalero.png")
load_skin("Brr Brr Patapim", "patapim.png")
load_skin("Bombardino Crocodillo", "bombardino.png")

current_skin = list(skins.keys())[0]

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = skins[current_skin]
        self.rect = self.image.get_rect(center=(WIDTH//2, HEIGHT-60))

    def update(self, keys):
        if keys[pygame.K_LEFT]: self.rect.x -= 5
        if keys[pygame.K_RIGHT]: self.rect.x += 5
        self.rect.clamp_ip(screen.get_rect())

class Coin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((20,20), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (255,215,0), (10,10), 10)
        self.rect = self.image.get_rect(center=(random.randint(20, WIDTH-20), 0))
        self.speed = random.randint(3,6)
    def update(self):
        self.rect.y += self.speed
        if self.rect.top > HEIGHT:
            self.kill()

def coin_game():
    global coins_total
    player = Player()
    all_sprites = pygame.sprite.Group(player)
    coins = pygame.sprite.Group()
    timer = 0
    score = 0
    running = True
    while running:
        clock.tick(60)
        for e in pygame.event.get():
            if e.type == pygame.QUIT: pygame.quit(); sys.exit()
        keys = pygame.key.get_pressed()
        player.update(keys)
        timer += 1
        if timer > 30:
            coins.add(Coin())
            all_sprites.add(coins)
            timer = 0
        coins.update()
        hits = pygame.sprite.spritecollide(player, coins, True)
        score += len(hits)
        screen.fill((255,255,255))
        all_sprites.draw(screen)
        screen.blit(FONT.render(f"Coins: {score}", True, (0,0,0)), (10,10))
        pygame.display.flip()
        if score >= 15:
            coins_total += score
            shop()
            return

def shop():
    global current_skin
    waiting = True
    while waiting:
        screen.fill((255,255,255))
        y = 100
        for i, skin in enumerate(skins.keys()):
            text = FONT.render(f"{skin} - {20 if skin != current_skin else 'Selected'}", True, (0,0,0))
            screen.blit(text, (100, y))
            y += 50
        pygame.display.flip()
        for e in pygame.event.get():
            if e.type == pygame.QUIT: pygame.quit(); sys.exit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_RETURN:
                    waiting = False

while True:
    coin_game()
