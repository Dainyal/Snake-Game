import random
import pygame

# 1. Initialize Pygame and set up the display
pygame.init()
screen = pygame.display.set_mode((1000, 1000))
pygame.display.set_caption("Starter Python Game")
clock = pygame.time.Clock()

# Player setup (x, y, width, height)
player = pygame.Rect(500, 500, 50, 50)
apple = pygame.Rect(800,800, 30,30)
speed = 50
running = True
direction = None
counter = 0

# 2. The Game Loop
while running:

    # Handle events (closing the window)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Handle continuous keyboard input
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        direction = pygame.K_LEFT
    elif keys[pygame.K_RIGHT]:
        direction = pygame.K_RIGHT
    elif keys[pygame.K_UP]:
        direction = pygame.K_UP
    elif keys[pygame.K_DOWN]:
        direction = pygame.K_DOWN

    if direction == pygame.K_LEFT and player.left > 0:
        player.x -= speed
    elif direction == pygame.K_RIGHT and player.right < 1000:
        player.x += speed
    elif direction == pygame.K_UP and player.top > 0:
        player.y -= speed
    elif direction == pygame.K_DOWN and player.bottom < 1000:
        player.y += speed

    # Draw everything
    screen.fill((30, 30, 30))

    grid_color = (70, 70, 70)
    cell_size = 50

    for x in range(0, 1000, cell_size):
        pygame.draw.line(screen, grid_color, (x, 0), (x, 1000))

    for y in range(0, 1000, cell_size):
        pygame.draw.line(screen, grid_color, (0, y), (1000, y))

    pygame.draw.rect(screen, (220, 50, 50), player)


    #draw apple every 5 frames
    if counter == 5:
             apple = pygame.Rect(
                 random.randrange(0, 1000, 50),
                 random.randrange(0, 1000, 50),
                 30, 30
                 )
             pygame.draw.rect(screen, (50, 220, 50), apple)
             counter = 0
    counter+=1
    print(counter)
    
    # Update the display and cap at 60 FPS
    pygame.display.flip()
    
    
    clock.tick(5)

pygame.quit()
