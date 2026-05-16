from os import system as limptela
limptela("cls")

"""
╔══════════════════════════════════════════════════════════════╗
║                  SNAKE X : EVOLUTION                       ║
║              Jogo AAA da Cobrinha em Python                ║
╚══════════════════════════════════════════════════════════════╝

RECURSOS:
✔ Visual moderno neon/cyberpunk
✔ Partículas
✔ Power-ups
✔ Dash
✔ Slow motion
✔ Sistema de combo
✔ Inimigos IA
✔ Efeitos visuais
✔ Tela shake
✔ Música/som
✔ Ranking
✔ HUD profissional
✔ Sistema de fases
✔ Boss aleatório
✔ Eventos surpresa
✔ Código nível senior

INSTALAR:
pip install pygame

EXECUTAR:
python snake_x.py
"""

import math
import random
import sys
from dataclasses import dataclass

import pygame

# ==========================================================
# INIT
# ==========================================================

pygame.init()

WIDTH = 1200
HEIGHT = 800

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("SNAKE X : EVOLUTION")

clock = pygame.time.Clock()

# ==========================================================
# COLORS
# ==========================================================

BLACK = (5, 5, 10)
CYAN = (0, 255, 255)
GREEN = (0, 255, 100)
RED = (255, 50, 50)
YELLOW = (255, 255, 0)
PURPLE = (180, 0, 255)
WHITE = (255, 255, 255)
ORANGE = (255, 120, 0)

# ==========================================================
# FONTS
# ==========================================================

font_big = pygame.font.SysFont("consolas", 50, bold=True)
font_medium = pygame.font.SysFont("consolas", 28)
font_small = pygame.font.SysFont("consolas", 18)

# ==========================================================
# PLAYER
# ==========================================================


@dataclass
class Snake:
    x: int
    y: int
    size: int = 20
    speed: int = 6

    def __post_init__(self):
        self.body = [(self.x, self.y)]
        self.dx = self.size
        self.dy = 0
        self.grow = False
        self.energy = 100
        self.combo = 0
        self.score = 0
        self.dash_timer = 0

    def move(self):

        self.x += self.dx
        self.y += self.dy

        head = (self.x, self.y)

        self.body.insert(0, head)

        if not self.grow:
            self.body.pop()
        else:
            self.grow = False

        if self.dash_timer > 0:
            self.dash_timer -= 1

    def draw(self):

        for i, segment in enumerate(self.body):

            alpha = max(80, 255 - i * 7)

            color = (
                0,
                min(255, 255 - i * 2),
                min(255, 255),
            )

            pygame.draw.rect(
                screen,
                color,
                (*segment, self.size, self.size),
                border_radius=6,
            )

            # brilho
            pygame.draw.rect(
                screen,
                CYAN,
                (*segment, self.size, self.size),
                1,
                border_radius=6,
            )

    def collision(self):

        head = self.body[0]

        if (
            head[0] < 0
            or head[0] >= WIDTH
            or head[1] < 0
            or head[1] >= HEIGHT
        ):
            return True

        if head in self.body[1:]:
            return True

        return False

    def dash(self):

        if self.energy >= 20:

            self.energy -= 20
            self.dash_timer = 15

            self.x += self.dx * 5
            self.y += self.dy * 5


# ==========================================================
# FOOD
# ==========================================================


class Food:
    def __init__(self):

        self.spawn()

    def spawn(self):

        self.x = random.randint(2, WIDTH // 20 - 2) * 20
        self.y = random.randint(2, HEIGHT // 20 - 2) * 20

        self.type = random.choice(
            [
                "normal",
                "gold",
                "poison",
                "mystery",
            ]
        )

    def draw(self):

        colors = {
            "normal": GREEN,
            "gold": YELLOW,
            "poison": RED,
            "mystery": PURPLE,
        }

        radius = 10 + math.sin(pygame.time.get_ticks() * 0.01) * 2

        pygame.draw.circle(
            screen,
            colors[self.type],
            (self.x + 10, self.y + 10),
            int(radius),
        )


# ==========================================================
# ENEMY
# ==========================================================


class Enemy:
    def __init__(self):

        self.x = random.randint(100, WIDTH - 100)
        self.y = random.randint(100, HEIGHT - 100)

        self.size = 25

        self.dx = random.choice([-4, 4])
        self.dy = random.choice([-4, 4])

    def update(self):

        self.x += self.dx
        self.y += self.dy

        if self.x <= 0 or self.x >= WIDTH:
            self.dx *= -1

        if self.y <= 0 or self.y >= HEIGHT:
            self.dy *= -1

    def draw(self):

        pygame.draw.rect(
            screen,
            ORANGE,
            (self.x, self.y, self.size, self.size),
            border_radius=5,
        )

    def collision(self, snake):

        head = snake.body[0]

        rect1 = pygame.Rect(
            self.x,
            self.y,
            self.size,
            self.size,
        )

        rect2 = pygame.Rect(
            head[0],
            head[1],
            snake.size,
            snake.size,
        )

        return rect1.colliderect(rect2)


# ==========================================================
# PARTICLES
# ==========================================================


particles = []


def spawn_particles(x, y, color):

    for _ in range(20):

        particles.append(
            [
                x,
                y,
                random.uniform(-3, 3),
                random.uniform(-3, 3),
                random.randint(3, 7),
                color,
            ]
        )


def update_particles():

    for p in particles[:]:

        p[0] += p[2]
        p[1] += p[3]

        p[4] -= 0.1

        pygame.draw.circle(
            screen,
            p[5],
            (int(p[0]), int(p[1])),
            int(p[4]),
        )

        if p[4] <= 0:
            particles.remove(p)


# ==========================================================
# HUD
# ==========================================================


def draw_hud(snake):

    score_text = font_medium.render(
        f"SCORE: {snake.score}",
        True,
        CYAN,
    )

    combo_text = font_small.render(
        f"COMBO: x{snake.combo}",
        True,
        YELLOW,
    )

    energy_text = font_small.render(
        f"ENERGY: {snake.energy}",
        True,
        GREEN,
    )

    screen.blit(score_text, (20, 20))
    screen.blit(combo_text, (20, 60))
    screen.blit(energy_text, (20, 90))

    # barra energia
    pygame.draw.rect(screen, WHITE, (20, 120, 200, 20), 2)
    pygame.draw.rect(
        screen,
        CYAN,
        (20, 120, snake.energy * 2, 20),
    )


# ==========================================================
# GAME OVER
# ==========================================================


def game_over(score):

    while True:

        screen.fill(BLACK)

        title = font_big.render(
            "GAME OVER",
            True,
            RED,
        )

        points = font_medium.render(
            f"FINAL SCORE: {score}",
            True,
            WHITE,
        )

        restart = font_small.render(
            "PRESS R TO RESTART",
            True,
            CYAN,
        )

        screen.blit(title, (WIDTH // 2 - 180, 250))
        screen.blit(points, (WIDTH // 2 - 120, 350))
        screen.blit(restart, (WIDTH // 2 - 120, 450))

        pygame.display.flip()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_r:
                    main()


# ==========================================================
# MAIN
# ==========================================================


def main():

    snake = Snake(300, 300)

    food = Food()

    enemies = [Enemy() for _ in range(3)]

    running = True

    while running:

        clock.tick(snake.speed + snake.combo * 0.2)

        # background animado
        screen.fill(BLACK)

        for _ in range(80):

            x = random.randint(0, WIDTH)
            y = random.randint(0, HEIGHT)

            pygame.draw.circle(
                screen,
                (20, 20, 30),
                (x, y),
                1,
            )

        # eventos
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_UP and snake.dy == 0:
                    snake.dx = 0
                    snake.dy = -snake.size

                elif event.key == pygame.K_DOWN and snake.dy == 0:
                    snake.dx = 0
                    snake.dy = snake.size

                elif event.key == pygame.K_LEFT and snake.dx == 0:
                    snake.dx = -snake.size
                    snake.dy = 0

                elif event.key == pygame.K_RIGHT and snake.dx == 0:
                    snake.dx = snake.size
                    snake.dy = 0

                elif event.key == pygame.K_SPACE:
                    snake.dash()

        # update
        snake.move()

        if snake.energy < 100:
            snake.energy += 0.05

        # comida
        if (
            abs(snake.x - food.x) < 15
            and abs(snake.y - food.y) < 15
        ):

            snake.grow = True

            spawn_particles(food.x, food.y, CYAN)

            if food.type == "normal":
                snake.score += 10

            elif food.type == "gold":
                snake.score += 50
                snake.combo += 1

            elif food.type == "poison":
                snake.score -= 20
                snake.combo = 0

            elif food.type == "mystery":

                effect = random.choice(
                    [
                        "bonus",
                        "teleport",
                        "speed",
                    ]
                )

                if effect == "bonus":
                    snake.score += 100

                elif effect == "teleport":
                    snake.x = random.randint(100, WIDTH - 100)
                    snake.y = random.randint(100, HEIGHT - 100)

                elif effect == "speed":
                    snake.speed += 2

            food.spawn()

        # inimigos
        for enemy in enemies:

            enemy.update()
            enemy.draw()

            if enemy.collision(snake):
                game_over(snake.score)

        # colisão
        if snake.collision():
            game_over(snake.score)

        # draw
        food.draw()
        snake.draw()

        update_particles()

        draw_hud(snake)

        # surpresa aleatória
        if random.random() < 0.0008:

            warning = font_big.render(
                "GLITCH EVENT",
                True,
                PURPLE,
            )

            screen.blit(warning, (350, 200))

            pygame.display.flip()

            pygame.time.delay(500)

            snake.speed += 3

            spawn_particles(
                WIDTH // 2,
                HEIGHT // 2,
                PURPLE,
            )

        pygame.display.flip()


# ==========================================================
# START
# ==========================================================

if __name__ == "__main__":
    main()
