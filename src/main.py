import pygame
import sys
from dice import D6

# Initialize Pygame
pygame.init()

# Constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
FELT_GREEN = (34, 139, 34)  # Dark green for the felt table
DARK_FELT_GREEN = (0, 100, 0)  # Darker green for the felt border

# Set up the game window
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Balahtzee")
clock = pygame.time.Clock()

# Create felt table dimensions (slightly smaller than window)
FELT_MARGIN = 50
FELT_WIDTH = WINDOW_WIDTH - (FELT_MARGIN * 2)
FELT_HEIGHT = WINDOW_HEIGHT - (FELT_MARGIN * 2)

# Create a die
die = D6()

def main():
    running = True
    
    while running:
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    die.roll()  # Roll the die when space is pressed
            
        # Update game state
        die.update()
        
        # Drawing
        screen.fill(BLACK)  # Fill screen with black
        
        # Draw the felt table (dark green rectangle with darker border)
        pygame.draw.rect(screen, DARK_FELT_GREEN, 
                        (FELT_MARGIN - 5, FELT_MARGIN - 5, 
                         FELT_WIDTH + 10, FELT_HEIGHT + 10))
        pygame.draw.rect(screen, FELT_GREEN, 
                        (FELT_MARGIN, FELT_MARGIN, 
                         FELT_WIDTH, FELT_HEIGHT))
        
        # Render the die in the center of the screen
        die_size = 100
        die_x = WINDOW_WIDTH // 2 - die_size // 2
        die_y = WINDOW_HEIGHT // 2 - die_size // 2
        die.render(screen, die_x, die_y, die_size)
        
        # Update the display
        pygame.display.flip()
        
        # Control the game's framerate
        clock.tick(FPS)

    # Clean up
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()