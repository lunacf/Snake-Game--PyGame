import pygame
import random
from pygame.locals import QUIT, KEYDOWN, K_UP, K_DOWN, K_LEFT, K_RIGHT, K_ESCAPE

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption('Snake Game')

clock = pygame.time.Clock()
game_over = False

# Game variables
snake_body = [[100, 50], [90, 50], [80, 50]]
direction = [10, 0] # Initial direction to the right
food_position = [random.randrange(1, 80) * 10, random.randrange(1, 60) * 10]
score = 0

def score_display(score):
    font = pygame.font.SysFont('Arial', 25)
    score_surface = font.render(f'Score: {score}', True, (255, 255, 255))
    screen.blit(score_surface, (10, 10))
    
# Main game loop

while not game_over:
    # Handle events
    for event in pygame.event.get():
        if event.type == QUIT:
            game_over = True
        elif event.type == KEYDOWN: # Handle key presses
            if event.key == pygame.K_LEFT:
                direction = [-10, 0]
            elif event.key == pygame.K_RIGHT:
                direction = [10, 0]
            elif event.key == pygame.K_UP:
                direction = [0, -10]
            elif event.key == pygame.K_DOWN:
                direction = [0, 10]
    
    # Updating logic
    current_head = snake_body[0]
    new_head = [current_head[0] + direction[0], current_head[1] + direction[1]]

    # Insert new head to position 0
    snake_body.insert(0, new_head)

    # Check collision with boundaries
    if(new_head[0] < 0 or new_head[0] >= 800 or new_head[1] < 0 or new_head[1] >= 600):
        game_over = True
    
    # Check collision with self
    if new_head in snake_body[1:]:
        game_over = True

    # Check if snake has eaten food
    if new_head == food_position:
        score += 10
        food_position = [random.randrange(1, 80) * 10, random.randrange(1, 60) * 10]
    else:
        snake_body.pop() # Remove tail segment

    # Rendering
    screen.fill((0, 0, 0)) # Clear screen with black
    score_display(score) # Display score

    for segment in snake_body:
        pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(segment[0], segment[1], 10, 10)) # Draw snake
    
    # Draw food (fuera del bucle de segmentos de la serpiente)
    pygame.draw.rect(screen, (255, 0, 0), pygame.Rect(food_position[0], food_position[1], 10, 10))

    pygame.display.flip() # Update display
    clock.tick(30) # Control game speed (30 FPS)

# Quit Pygame
pygame.quit()