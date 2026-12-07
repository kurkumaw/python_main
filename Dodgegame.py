import pygame
import random

pygame.init()

class Enemy:
    def __init__(self):
        self.rect = pygame.Rect(random.randint(20, 540), 0, 40, 40)
        self.speed = 6

    def move(self):
        self.rect.y += self.speed
        if self.rect.y > 450:
            self.rect.x = random.randint(20, 540)
            self.rect.y = 0

    def draw(self, screen):
        pygame.draw.rect(screen, pygame.Color("crimson"), self.rect)

class DodgeGame:
    def __init__(self):
        self.screen = pygame.display.set_mode((600, 450))
        pygame.display.set_caption("Увернись от блоков")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("arial", 36)
        self.running = True
        self.game_over = False
        self.player = pygame.Rect(275, 380, 50, 50)
        self.enemy = Enemy()

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN and self.game_over:
                    if event.key == pygame.K_r:
                        self.game_over = False
                        self.enemy.rect.y = 0

            if not self.game_over:
                keys = pygame.key.get_pressed()
                if keys[pygame.K_LEFT] and self.player.x > 0:
                    self.player.x -= 7
                if keys[pygame.K_RIGHT] and self.player.x < 550:
                    self.player.x += 7

                self.enemy.move()
                if self.player.colliderect(self.enemy.rect):
                    self.game_over = True

                self.screen.fill(pygame.Color("darkslategray"))
                pygame.draw.rect(screen := self.screen, pygame.Color("deepskyblue"), self.player)
                self.enemy.draw(self.screen)
            else:
                self.screen.fill(pygame.Color("black"))
                text = self.font.render("GAME OVER! Жми R", True, pygame.Color("white"))
                self.screen.blit(text, (140, 200))

            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()

DodgeGame().run()
