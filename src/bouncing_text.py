#!/usr/bin/env python3
"""
두바이쫀득쿠키 - 화면 가장자리에서 튕기는 텍스트
"""

import pygame
import sys
import random

# 초기화
pygame.init()

# 화면 설정
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.NOFRAME)
pygame.display.set_caption("두바이쫀득쿠키")

# 색상
BLACK = (0, 0, 0)

def random_color():
    return (random.randint(50, 255), random.randint(50, 255), random.randint(50, 255))

class BouncingText:
    def __init__(self):
        self.font = pygame.font.SysFont('AppleGothic', 48)
        self.text = "두바이쫀득쿠키"
        self.color = random_color()
        self.surface = self.font.render(self.text, True, self.color)
        self.rect = self.surface.get_rect()
        self.rect.x = random.randint(0, SCREEN_WIDTH - self.rect.width)
        self.rect.y = random.randint(0, SCREEN_HEIGHT - self.rect.height)
        self.dx = random.choice([-4, -3, 3, 4])
        self.dy = random.choice([-4, -3, 3, 4])

    def update(self):
        self.rect.x += self.dx
        self.rect.y += self.dy

        # 벽에 부딪히면 튕기고 색상 변경
        if self.rect.left <= 0 or self.rect.right >= SCREEN_WIDTH:
            self.dx = -self.dx
            self.color = random_color()
            self.surface = self.font.render(self.text, True, self.color)

        if self.rect.top <= 0 or self.rect.bottom >= SCREEN_HEIGHT:
            self.dy = -self.dy
            self.color = random_color()
            self.surface = self.font.render(self.text, True, self.color)

    def draw(self, surface):
        surface.blit(self.surface, self.rect)

def main():
    clock = pygame.time.Clock()
    bouncing_text = BouncingText()

    # ESC 안내 폰트
    small_font = pygame.font.SysFont('AppleGothic', 20)
    esc_text = small_font.render("ESC: 종료", True, (100, 100, 100))

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        bouncing_text.update()

        screen.fill(BLACK)
        bouncing_text.draw(screen)
        screen.blit(esc_text, (10, 10))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
