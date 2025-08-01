import pygame
import sys
import random


TILE_SIZE = 100
GRID_SIZE = 3
WINDOW_SIZE = TILE_SIZE * GRID_SIZE
FONT_SIZE = 48

def create_puzzle():
    nums = list(range(1, GRID_SIZE * GRID_SIZE))
    nums.append(0)
    random.shuffle(nums)
    return [nums[i:i+GRID_SIZE] for i in range(0, len(nums), GRID_SIZE)]

def find_empty(puzzle):
    for y in range(GRID_SIZE):
        for x in range(GRID_SIZE):
            if puzzle[y][x] == 0:
                return x, y

def is_solved(puzzle):
    nums = [puzzle[y][x] for y in range(GRID_SIZE) for x in range(GRID_SIZE)]
    return nums == list(range(1, GRID_SIZE * GRID_SIZE)) + [0]

def move(puzzle, dx, dy):
    x, y = find_empty(puzzle)
    nx, ny = x + dx, y + dy
    if 0 <= nx < GRID_SIZE and 0 <= ny < GRID_SIZE:
        puzzle[y][x], puzzle[ny][nx] = puzzle[ny][nx], puzzle[y][x]

def draw(screen, puzzle, font):
    screen.fill((30, 30, 30))
    for y in range(GRID_SIZE):
        for x in range(GRID_SIZE):
            value = puzzle[y][x]
            rect = pygame.Rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE)
            if value != 0:
                pygame.draw.rect(screen, (70, 130, 180), rect)
                text = font.render(str(value), True, (255, 255, 255))
                text_rect = text.get_rect(center=rect.center)
                screen.blit(text, text_rect)
            pygame.draw.rect(screen, (0, 0, 0), rect, 2)

def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
    pygame.display.set_caption("Sliding Puzzle")
    font = pygame.font.Font(None, FONT_SIZE)
    puzzle = create_puzzle()

    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    move(puzzle, 0, 1)
                elif event.key == pygame.K_DOWN:
                    move(puzzle, 0, -1)
                elif event.key == pygame.K_LEFT:
                    move(puzzle, 1, 0)
                elif event.key == pygame.K_RIGHT:
                    move(puzzle, -1, 0)
                elif event.key == pygame.K_r:
                    puzzle = create_puzzle()

        draw(screen, puzzle, font)
        if is_solved(puzzle):
            text = font.render("Solved!", True, (0, 255, 0))
            screen.blit(text, (WINDOW_SIZE // 2 - text.get_width() // 2, WINDOW_SIZE // 2 - text.get_height() // 2))
        pygame.display.flip()
        clock.tick(30)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()