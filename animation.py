import pygame
import animate as spritesheet
from game import Game
import os
import math

class Animation:
    def __init__(self):
        self.SCREEN_WIDTH = 500
        self.SCREEN_HEIGHT = 500
        self.x = 0
        self.y = 0
        self.velocityX = 0
        self.velocityY = 0
        self.facing_left = False
        self.kick = False

        self.screen = pygame.display.set_mode((self.SCREEN_WIDTH, self.SCREEN_HEIGHT))
        pygame.display.set_caption('Animation')
        current_dir = os.path.dirname(__file__)
        image_path = os.path.join(current_dir, 'doux.png')
        sprite_sheet_image = pygame.image.load(image_path).convert_alpha()
        sprite_sheet = spritesheet.SpriteSheet(sprite_sheet_image)

        self.BG = (50, 50, 50)
        self.BLACK = (0, 0, 0)

        self.animation_list = []
        animation_steps = [4, 6, 3, 4]
        self.action = 0
        self.last_update = pygame.time.get_ticks()
        self.animation_cooldown = 100
        self.frame = 0
        self.kick_cooldown = 750
        self.last_kick = pygame.time.get_ticks()

        step_counter = 0
        for animation in animation_steps:
            temp_img_list = []
            for _ in range(animation):
                temp_img_list.append(sprite_sheet.get_image(step_counter, 24, 24, 3, self.BLACK))
                step_counter += 1
            self.animation_list.append(temp_img_list)

        self.clock = pygame.time.Clock()
        self.FPS = 60

    def run(self):
        pygame.event.clear()
        running = True
        while running:
            kick_time = pygame.time.get_ticks()
            if kick_time - self.last_kick >= self.kick_cooldown:
                self.kick = True

            self.screen.fill(self.BG)

            if self.velocityX != 0 and self.velocityY != 0:
                norm = math.sqrt(2)
                self.x += self.velocityX / norm
                self.y += self.velocityY / norm
            else:
                self.x += self.velocityX
                self.y += self.velocityY

            if self.x < 0:
                self.x = 0
                self.velocityX = 0
            if self.x > self.SCREEN_WIDTH - 72:
                self.x = self.SCREEN_WIDTH - 72
                self.velocityX = 0
            if self.y < 0:
                self.y = 0
                self.velocityY = 0
            if self.y > self.SCREEN_HEIGHT - 72:
                self.y = self.SCREEN_HEIGHT - 72
                self.velocityY = 0

            current_time = pygame.time.get_ticks()
            if current_time - self.last_update >= self.animation_cooldown:
                self.frame += 1
                self.last_update = current_time
                if self.frame >= len(self.animation_list[self.action]):
                    self.frame = 0
                    if self.action == 2:
                        self.action = 1 if (self.velocityX != 0 or self.velocityY != 0) else 0

            img = self.animation_list[self.action][self.frame]
            if self.facing_left:
                img = pygame.transform.flip(img, True, False)
            self.screen.blit(img, (self.x, self.y))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_BACKSPACE:
                        running = False
                    if event.key in (pygame.K_RIGHT, pygame.K_d):
                        self.velocityX = 2
                        self.action = 1
                        self.frame = 0
                        self.facing_left = False
                    if event.key in (pygame.K_LEFT, pygame.K_a):
                        self.velocityX = -2
                        self.action = 1
                        self.frame = 0
                        self.facing_left = True
                    if event.key in (pygame.K_DOWN, pygame.K_s):
                        self.velocityY = 2
                        self.action = 1
                        self.frame = 0
                    if event.key in (pygame.K_UP, pygame.K_w):
                        self.velocityY = -2
                        self.action = 1
                        self.frame = 0
                if event.type == pygame.KEYUP:
                    if event.key in (pygame.K_RIGHT, pygame.K_d):
                        self.velocityX = 0
                    if event.key in (pygame.K_LEFT, pygame.K_a):
                        self.velocityX = 0
                    if event.key in (pygame.K_DOWN, pygame.K_s):
                        self.velocityY = 0
                    if event.key in (pygame.K_UP, pygame.K_w):
                        self.velocityY = 0
                    if self.velocityX == 0 and self.velocityY == 0:
                        self.action = 0
                        self.frame = 0

            pygame.display.update()
            self.clock.tick(self.FPS)
