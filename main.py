import pygame
import random
import math

#CONFIG
HEIGHT = 780
WIDTH = 1560

MAP_X = 16
MAP_Y = 12

BLOCK_HEIGHT = HEIGHT / MAP_Y
BLOCK_WIDTH  = (WIDTH / 2) / MAP_X

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
running = True
dt = 0
angle_change = 3.5 * dt
FOV = math.pi / 3
RAY_COUNT = WIDTH
player_angle = 0

player_pos = pygame.Vector2(1 * BLOCK_WIDTH + BLOCK_WIDTH / 2, 1 * BLOCK_HEIGHT + BLOCK_HEIGHT / 2)
player_direction = pygame.Vector2(math.cos(player_angle), math.sin(player_angle)).normalize()


map = [
    "################",
    "#..............#",
    "#..####..####..#",
    "#..#..#..#..#..#",
    "#..####..####..#",
    "#..............#",
    "#..####..####..#",
    "#..#..#..#..#..#",
    "#..####..####..#",
    "#..............#",
    "#..............#",
    "################",
]

def single_ray(ray_angle, player_pos):
    ray_pos = pygame.Vector2(player_pos)
    ray_direction = pygame.Vector2(math.cos(ray_angle), math.sin(ray_angle)).normalize()
    move_vector = ray_direction * 5

    while True:
        ray_pos += move_vector

        map_x = int(ray_pos.x / BLOCK_WIDTH)
        map_y = int(ray_pos.y / BLOCK_HEIGHT)

        if map_y < 0 or map_y >= MAP_Y or map_x < 0 or map_x >= MAP_X:
            break

        if map[map_y][map_x] == '#':
            break

    return (ray_pos - player_pos).length()

def cast_rays(player_angle, FOV, RAY_COUNT, player_pos):
    distances = []
    start_angle = player_angle - FOV / 2
    change_angle = FOV / RAY_COUNT

    for i in range(RAY_COUNT):
        ray_angle = start_angle + i * change_angle
        distances.append(single_ray(ray_angle, player_pos))

    return distances

def get_wall_color(distance, max_distance):
    distance = min(distance, max_distance)
    
    brightness = 255 - int((distance / max_distance) * 255)
    brightness = max(0, min(brightness, 255))

    return (brightness, brightness, brightness)



while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("purple")

    for i in range(MAP_Y):
        for j in range(MAP_X):
            if map[i][j] == "#":
                pygame.draw.rect(screen,"black",pygame.Rect(round(j * BLOCK_WIDTH), round(i * BLOCK_HEIGHT), round(BLOCK_WIDTH), round(BLOCK_HEIGHT)))
            else:
                pygame.draw.rect(screen,"white",pygame.Rect(round(j * BLOCK_WIDTH), round(i * BLOCK_HEIGHT), round(BLOCK_WIDTH), round(BLOCK_HEIGHT)))

        

    #-------------------------------------------------------------PLAYER-------------------------------------------------------------
    pygame.draw.circle(screen, "red", player_pos, 10)
    pygame.draw.circle(screen, "black", (player_pos.x + player_direction.x * 5, player_pos.y + player_direction.y * 5), 2)
    #--------------------------------------------------------------------------------------------------------------------------------

    

    #-------------------------------------------------------------SCENE--------------------------------------------------------------
    pygame.draw.rect(screen, "cyan", pygame.Rect(WIDTH/2, 0, WIDTH/2, HEIGHT/2))
    pygame.draw.rect(screen, "green", pygame.Rect(WIDTH/2, HEIGHT/2, WIDTH/2, HEIGHT/2))

    distances = cast_rays(player_angle, FOV, RAY_COUNT, player_pos)

    WALL_WIDTH = (WIDTH / 2) / RAY_COUNT
    max_distance = max(distances)

    for i, dist in enumerate(distances):
        color = get_wall_color(dist, max_distance)
        WALL_HEIGHT = min(HEIGHT, (BLOCK_HEIGHT * 500) / (dist + 0.0001))

        x = WIDTH // 2 + i * WALL_WIDTH
        y = HEIGHT // 2 - WALL_HEIGHT // 2

        pygame.draw.rect(screen, color, pygame.Rect(x, y, WALL_WIDTH + 1, WALL_HEIGHT))



    pygame.display.flip()
    #----------------------------------------------------------------------------------------------------------------------------------
    #-------------------------------------------------------------MOVEMENT-------------------------------------------------------------
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        move_vector = player_direction * 200 * dt
        new_x = player_pos.x + move_vector.x
        new_y = player_pos.y + move_vector.y

        if map[int(new_y / BLOCK_HEIGHT)][int(new_x / BLOCK_WIDTH)] == '.':
            player_pos.x = new_x
            player_pos.y = new_y

    if keys[pygame.K_a]:
        player_angle -= angle_change
        player_direction = pygame.Vector2(math.cos(player_angle), math.sin(player_angle)).normalize()

    if keys[pygame.K_d]:
        player_angle += angle_change
        player_direction = pygame.Vector2(math.cos(player_angle), math.sin(player_angle)).normalize()
    #----------------------------------------------------------------------------------------------------------------------------------

    dt = clock.tick(60) / 1000
    angle_change = 3.5 * dt

pygame.quit()
