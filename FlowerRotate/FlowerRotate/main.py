import pygame
import math
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rotating Flower")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
PINK = (255, 105, 180)
HOT_PINK = (255, 20, 147)
LIGHT_PINK = (255, 182, 193)
YELLOW = (255, 215, 0)
ORANGE = (255, 140, 0)

# Flower parameters
CENTER_X, CENTER_Y = WIDTH // 2, HEIGHT // 2
PETAL_RADIUS = 50
PETAL_DISTANCE = 80
NUM_PETALS = 8
CENTER_RADIUS = 30

# Rotation angle
angle = 0
rotation_speed = 1  # degrees per frame

# Clock for controlling frame rate
clock = pygame.time.Clock()
FPS = 60

# Fonts for text rendering (cached to avoid recreation each frame)
font = pygame.font.Font(None, 30)
name_font = pygame.font.Font(None, 48)

def draw_flower(surface, center_x, center_y, rotation_angle):
    """Draw a flower with rotating petals"""
    # Draw petals
    for i in range(NUM_PETALS):
        # Calculate petal position
        petal_angle = math.radians(rotation_angle + (360 / NUM_PETALS) * i)
        petal_x = center_x + PETAL_DISTANCE * math.cos(petal_angle)
        petal_y = center_y + PETAL_DISTANCE * math.sin(petal_angle)
        
        # Alternate between pink shades for variety
        if i % 2 == 0:
            petal_color = PINK
        else:
            petal_color = HOT_PINK
        
        # Draw petal (circle for simplicity)
        pygame.draw.circle(surface, petal_color, (int(petal_x), int(petal_y)), PETAL_RADIUS)
        # Add a border to each petal
        pygame.draw.circle(surface, HOT_PINK, (int(petal_x), int(petal_y)), PETAL_RADIUS, 3)
    
    # Draw flower center with gradient effect
    pygame.draw.circle(surface, ORANGE, (center_x, center_y), CENTER_RADIUS)
    pygame.draw.circle(surface, YELLOW, (center_x, center_y), CENTER_RADIUS - 8)
    # Add small dots in the center for detail
    for i in range(8):
        dot_angle = math.radians(45 * i)
        dot_x = center_x + 12 * math.cos(dot_angle)
        dot_y = center_y + 12 * math.sin(dot_angle)
        pygame.draw.circle(surface, ORANGE, (int(dot_x), int(dot_y)), 3)

def main():
    global angle
    
    running = True
    while running:
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
        
        # Clear screen
        screen.fill(WHITE)
        
        # Draw the rotating flower
        draw_flower(screen, CENTER_X, CENTER_Y, angle)
        
        # Update rotation angle
        angle += rotation_speed
        if angle >= 360:
            angle -= 360
        
        # Display names above the flower
        names_text = name_font.render("Pranav Sarthak and Aman", True, BLACK)
        screen.blit(names_text, (WIDTH // 2 - names_text.get_width() // 2, 80))
        
        # Display instructions
        text = font.render("Rotating Flower - Press ESC to quit", True, BLACK)
        screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 20))
        
        # Update display
        pygame.display.flip()
        
        # Control frame rate
        clock.tick(FPS)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
