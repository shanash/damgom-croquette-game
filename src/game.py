#!/usr/bin/env python3
"""
담곰고로케 게임
- 농담곰이 하늘에서 떨어지는 두더지고로케를 피하는 게임
"""

import pygame
import random
import os
import sys
from PIL import Image
import io

# 초기화
pygame.init()

# 화면 설정
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 800
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.NOFRAME)
pygame.display.set_caption("담곰고로케")

# 항상 최상위에 표시 (macOS)
try:
    from AppKit import NSApplication, NSApp, NSFloatingWindowLevel
    NSApp.activateIgnoringOtherApps_(True)
    # Pygame 윈도우를 최상위로
    import Quartz
    from Quartz import CGWindowListCopyWindowInfo, kCGWindowListOptionOnScreenOnly, kCGNullWindowID
except:
    pass

# 색상
WHITE = (255, 255, 255)
SKY_BLUE = (135, 206, 235)
BLACK = (0, 0, 0)

# 경로 설정 (pyinstaller 지원)
def resource_path(relative_path):
    """PyInstaller 패키징 시 리소스 경로 반환"""
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), relative_path)

DAMGOM_IMG = resource_path(os.path.join("docs", "damgom-croquette.jpg"))
CROQUETTE_IMG = resource_path("image.jpg")

# PIL로 이미지 로드 후 Pygame Surface로 변환
def load_image(path, size):
    pil_img = Image.open(path).convert("RGBA")
    pil_img = pil_img.resize(size, Image.Resampling.LANCZOS)
    raw_data = pil_img.tobytes()
    return pygame.image.fromstring(raw_data, size, "RGBA")

# 이미지 로드 및 크기 조정
damgom = load_image(DAMGOM_IMG, (80, 80))
croquette = load_image(CROQUETTE_IMG, (50, 50))

# 플레이어 (농담곰)
class Player:
    def __init__(self):
        self.image = damgom
        self.rect = self.image.get_rect()
        self.rect.centerx = SCREEN_WIDTH // 2
        self.rect.bottom = SCREEN_HEIGHT - 20
        self.speed = 8

    def move(self, dx):
        self.rect.x += dx * self.speed
        # 화면 경계 체크
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH

    def draw(self, surface):
        surface.blit(self.image, self.rect)

# 떨어지는 고로케
class FallingCroquette:
    def __init__(self):
        self.image = croquette
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, SCREEN_WIDTH - self.rect.width)
        self.rect.y = -self.rect.height
        self.speed = random.randint(3, 7)

    def update(self):
        self.rect.y += self.speed
        return self.rect.top > SCREEN_HEIGHT

    def draw(self, surface):
        surface.blit(self.image, self.rect)

# 게임 클래스
class Game:
    def __init__(self):
        self.player = Player()
        self.croquettes = []
        self.score = 0
        self.game_over = False
        self.font = pygame.font.Font(None, 48)
        self.small_font = pygame.font.Font(None, 32)
        self.spawn_timer = 0
        self.spawn_delay = 30  # 프레임 단위
        self.clock = pygame.time.Clock()

    def spawn_croquette(self):
        self.croquettes.append(FallingCroquette())

    def check_collision(self):
        for croquette in self.croquettes:
            if self.player.rect.colliderect(croquette.rect):
                return True
        return False

    def run(self):
        running = True

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    if event.key == pygame.K_r and self.game_over:
                        # 재시작
                        self.__init__()

            if not self.game_over:
                # 키 입력
                keys = pygame.key.get_pressed()
                if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                    self.player.move(-1)
                if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                    self.player.move(1)

                # 고로케 생성
                self.spawn_timer += 1
                if self.spawn_timer >= self.spawn_delay:
                    self.spawn_croquette()
                    self.spawn_timer = 0
                    # 점점 빨라지게
                    if self.spawn_delay > 10:
                        self.spawn_delay -= 0.5

                # 고로케 업데이트
                for croquette in self.croquettes[:]:
                    if croquette.update():
                        self.croquettes.remove(croquette)
                        self.score += 1

                # 충돌 체크
                if self.check_collision():
                    self.game_over = True

            # 그리기
            screen.fill(SKY_BLUE)

            self.player.draw(screen)
            for croquette in self.croquettes:
                croquette.draw(screen)

            # 점수 표시
            score_text = self.font.render(f"Score: {self.score}", True, BLACK)
            screen.blit(score_text, (10, 10))

            # 게임 오버 표시
            if self.game_over:
                overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
                overlay.fill(BLACK)
                overlay.set_alpha(128)
                screen.blit(overlay, (0, 0))

                game_over_text = self.font.render("GAME OVER!", True, WHITE)
                text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 30))
                screen.blit(game_over_text, text_rect)

                final_score = self.font.render(f"Final Score: {self.score}", True, WHITE)
                score_rect = final_score.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 20))
                screen.blit(final_score, score_rect)

                restart_text = self.small_font.render("Press R to restart, ESC to quit", True, WHITE)
                restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 70))
                screen.blit(restart_text, restart_rect)

            # ESC 안내
            esc_text = self.small_font.render("ESC: Quit", True, BLACK)
            screen.blit(esc_text, (SCREEN_WIDTH - 100, 10))

            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()
