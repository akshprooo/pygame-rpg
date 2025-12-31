import random
import pygame
import sys

TILE_SIZE = 25
FPS = 60

MAX_HEIGHT = 10
SMOOTH_PASSES = 3

CHUNK_SIZE = 16
CAMERA_LERP_SPEED = 0.1

PLAYER_SPEED = 6

PLAYER_COLOR = (255, 0, 0)

world = {}

def gen_terrain(width, height, max_height):
    return [
        [random.randint(0, max_height) for _ in range(width)]
        for _ in range(height)
    ]

def smooth_terrain(terrain, passes=1):
    h = len(terrain)
    w = len(terrain[0])

    for _ in range(passes):
        new_map = [[0] * w for _ in range(h)]

        for y in range(h):
            for x in range(w):
                total = 0
                count = 0

                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        ny, nx = y + dy, x + dx
                        if 0 <= ny < h and 0 <= nx < w:
                            total += terrain[ny][nx]
                            count += 1

                new_map[y][x] = round(total / count)

        terrain = new_map

    return terrain

def generate_chunk(cx, cy):
    terrain = gen_terrain(CHUNK_SIZE, CHUNK_SIZE, MAX_HEIGHT)
    return smooth_terrain(terrain, SMOOTH_PASSES)

def get_tile(wx, wy):
    cx = wx // CHUNK_SIZE
    cy = wy // CHUNK_SIZE

    if (cx, cy) not in world:
        world[(cx, cy)] = generate_chunk(cx, cy)

    lx = wx % CHUNK_SIZE
    ly = wy % CHUNK_SIZE

    return world[(cx, cy)][ly][lx]

def height_to_color(h):
    if h <= 2:
        return (30, 80, 200)     # water
    elif h <= 4:
        return (240, 220, 130)  # sand
    elif h <= 7:
        return (50, 160, 60)    # grass
    elif h <= 9:
        return (120, 120, 120) # mountain
    else:
        return (245, 245, 245) # snow

def render_visible_world(screen, camera_x, camera_y):
    start_x = camera_x // TILE_SIZE
    start_y = camera_y // TILE_SIZE

    tiles_x = screen.get_width() // TILE_SIZE + 2
    tiles_y = screen.get_height() // TILE_SIZE + 2

    for y in range(start_y, start_y + tiles_y):
        for x in range(start_x, start_x + tiles_x):
            tile = get_tile(x, y)

            screen_x = x * TILE_SIZE - camera_x
            screen_y = y * TILE_SIZE - camera_y

            pygame.draw.rect(
                screen,
                height_to_color(tile),
                (screen_x, screen_y, TILE_SIZE, TILE_SIZE)
            )

pygame.init()
def_screen_size = [900,600]
SCREEN = pygame.display.set_mode(def_screen_size, pygame.RESIZABLE)
pygame.display.set_caption("RPG Survival Engine")
clock = pygame.time.Clock()

player_x = 0
player_y = 0

camera_x = 0.0
camera_y = 0.0

move_accumulator = 0.0

running = True
while running:
    dt = clock.tick(FPS) / 1000  # seconds
    move_accumulator += dt

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    step_time = 1 / PLAYER_SPEED

    if move_accumulator >= step_time:
        if keys[pygame.K_w]:
            player_y -= 1
            move_accumulator = 0
        elif keys[pygame.K_s]:
            player_y += 1
            move_accumulator = 0
        elif keys[pygame.K_a]:
            player_x -= 1
            move_accumulator = 0
        elif keys[pygame.K_d]:
            player_x += 1
            move_accumulator = 0

    target_camera_x = player_x * TILE_SIZE - SCREEN.get_width() // 2
    target_camera_y = player_y * TILE_SIZE - SCREEN.get_height() // 2

    camera_x += (target_camera_x - camera_x) * CAMERA_LERP_SPEED
    camera_y += (target_camera_y - camera_y) * CAMERA_LERP_SPEED

    cam_x = int(camera_x)
    cam_y = int(camera_y)

    SCREEN.fill((0, 0, 0))
    render_visible_world(SCREEN, cam_x, cam_y)

    # player
    pygame.draw.rect(
        SCREEN,
        PLAYER_COLOR,
        (
            player_x * TILE_SIZE - cam_x,
            player_y * TILE_SIZE - cam_y,
            TILE_SIZE,
            TILE_SIZE
        )
    )

    pygame.display.flip()

pygame.quit()
sys.exit()
