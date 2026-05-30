import pygame


class SpriteSheet:
    def __init__(self, image):
        self.sheet = image

    def get_image(self, frame, width, height, scale, color):
        image = pygame.Surface((width, height), pygame.SRCALPHA)
        image.blit(self.sheet, (0, 0), ((frame * width), 0, width, height))
        image = pygame.transform.scale(image, (width * scale, height * scale))
        return image


class Animator:
    def __init__(self, sprite_sheet, animation_steps, width, height, scale, color, cooldown=100):
        self.animation_steps = animation_steps
        self.cooldown = cooldown
        self.action = 0
        self.frame = 0
        self.last_update = pygame.time.get_ticks()

        step_counter = 0
        self.animation_list = []
        for steps in animation_steps:
            frames = []
            for _ in range(steps):
                frames.append(sprite_sheet.get_image(step_counter, width, height, scale, color))
                step_counter += 1
            self.animation_list.append(frames)

    def set_action(self, action):
        if action != self.action:
            self.action = action
            self.frame = 0

    def update(self):
        now = pygame.time.get_ticks()
        if now - self.last_update >= self.cooldown:
            self.frame = (self.frame + 1) % len(self.animation_list[self.action])
            self.last_update = now

    def draw(self, surface, x, y):
        surface.blit(self.animation_list[self.action][self.frame], (x, y))
