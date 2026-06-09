import pygame
import random

pygame.init()

# Bigger screen
WIDTH, HEIGHT = 500, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird Advanced")

# Colors
SKY = (135, 206, 235)
GROUND = (222, 184, 135)
PIPE = (34, 139, 34)
BIRD = (255, 255, 0)
TEXT = (0, 0, 0)

font_big = pygame.font.SysFont(None, 60)
font_small = pygame.font.SysFont(None, 30)

clock = pygame.time.Clock()

def draw_text(text, font, color, x, y):
    img = font.render(text, True, color)
    screen.blit(img, (x, y))

def game():
    bird_x = 100
    bird_y = 300
    velocity = 0

    # Slower movement
    gravity = 0.3
    jump = -7

    pipe_width = 70
    gap = 170
    pipe_x = WIDTH
    pipe_height = random.randint(150, 400)

    score = 0
    started = False

    running = True
    while running:
        screen.fill(SKY)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    started = True
                    velocity = jump

        if started:
            velocity += gravity
            bird_y += velocity
            pipe_x -= 3   # slower pipes

        # Reset pipes
        if pipe_x < -pipe_width:
            pipe_x = WIDTH
            pipe_height = random.randint(150, 400)
            score += 1

        # Draw bird (circle)
        pygame.draw.circle(screen, BIRD, (bird_x, int(bird_y)), 15)

        # Draw pipes
        pygame.draw.rect(screen, PIPE, (pipe_x, 0, pipe_width, pipe_height))
        pygame.draw.rect(screen, PIPE, (pipe_x, pipe_height + gap, pipe_width, HEIGHT))

        # Draw ground
        pygame.draw.rect(screen, GROUND, (0, HEIGHT - 60, WIDTH, 60))

        # Score
        draw_text(str(score), font_big, TEXT, WIDTH//2 - 10, 20)

        # Start message
        if not started:
            draw_text("Press SPACE to Start", font_small, TEXT, 130, 350)

        # Collision
        if started and (
            bird_y < 0 or bird_y > HEIGHT - 60 or
            (bird_x + 15 > pipe_x and bird_x - 15 < pipe_x + pipe_width and
             (bird_y - 15 < pipe_height or bird_y + 15 > pipe_height + gap))
        ):
            return score

        pygame.display.update()
        clock.tick(60)

def game_over(score):
    while True:
        screen.fill((255, 255, 255))

        draw_text("GAME OVER", font_big, TEXT, 120, 250)
        draw_text(f"Score: {score}", font_small, TEXT, 200, 320)
        draw_text("Press R to Restart", font_small, TEXT, 150, 370)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return True

# Main loop
while True:
    result = game()
    if result is False:
        break
    if not game_over(result):
        break

pygame.quit()