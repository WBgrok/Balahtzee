import random
import pygame
import math

class D6:
    """
    A class representing a six-sided die (D6).
    """
    def __init__(self):
        """
        Initialize a D6 die.
        The current value starts as None until the die is rolled.
        """
        self.value = None
        self.sides = 6
        self.is_rolling = False
        self.roll_frames = 0
        self.roll_animation_length = 20  # Number of frames for roll animation
        self.final_roll_value = None  # Store the final value during animation
        
        # Animation parameters (will be randomized on each roll)
        self.bounce_speed = 0.5
        self.bounce_height = 30
        self.spin_speed = 0.4
        self.spin_amount = 5
        self.pulse_speed = 0.3
        self.pulse_amount = 10
        
        # Define dot positions for each face (relative to die size)
        self.dot_positions = {
            1: [(0.5, 0.5)],
            2: [(0.25, 0.25), (0.75, 0.75)],
            3: [(0.25, 0.25), (0.5, 0.5), (0.75, 0.75)],
            4: [(0.25, 0.25), (0.75, 0.25), (0.25, 0.75), (0.75, 0.75)],
            5: [(0.25, 0.25), (0.75, 0.25), (0.5, 0.5), (0.25, 0.75), (0.75, 0.75)],
            6: [(0.25, 0.25), (0.75, 0.25), (0.25, 0.5), (0.75, 0.5), (0.25, 0.75), (0.75, 0.75)]
        }

    def roll(self) -> None:
        """
        Start the roll animation sequence.
        The final value will be set when the animation completes.
        """
        if not self.is_rolling:
            self.is_rolling = True
            self.roll_frames = 0
            self.final_roll_value = random.randint(1, self.sides)
            
            # Randomize animation parameters for this roll
            self.bounce_speed = random.uniform(0.3, 0.7)
            self.bounce_height = random.uniform(20, 40)
            self.spin_speed = random.uniform(0.3, 0.6)
            self.spin_amount = random.uniform(3, 8)
            self.pulse_speed = random.uniform(0.2, 0.4)
            self.pulse_amount = random.uniform(8, 15)
            
            # Randomly decide initial direction
            self.direction = random.choice([-1, 1])
            
    def update(self) -> None:
        """
        Update the die's animation state.
        Should be called once per frame.
        """
        if self.is_rolling:
            self.roll_frames += 1
            if self.roll_frames < self.roll_animation_length:
                # During animation, show random values
                self.value = random.randint(1, self.sides)
            else:
                # Animation complete
                self.value = self.final_roll_value
                self.is_rolling = False
    
    def get_value(self) -> int | None:
        """
        Get the current value of the die.
        
        Returns:
            int | None: The current value of the die, or None if it hasn't been rolled
        """
        return self.value
        
    def render(self, screen: pygame.Surface, x: int, y: int, size: int):
        """
        Render the die on the screen at the specified position and size.
        
        Args:
            screen: The pygame surface to draw on
            x: The x coordinate of the top-left corner
            y: The y coordinate of the top-left corner
            size: The width and height of the die
        """
        if self.is_rolling:
            # Add bouncing effect during roll
            bounce_height = abs(math.sin(self.roll_frames * self.bounce_speed)) * self.bounce_height
            y = y - int(bounce_height)
            
            # Add size pulsing during roll
            size_pulse = abs(math.sin(self.roll_frames * self.pulse_speed)) * self.pulse_amount
            size = int(size + size_pulse)
            
            # Add rotation effect by offsetting the die position
            x_offset = math.sin(self.roll_frames * self.spin_speed) * self.spin_amount
            x = x + int(x_offset * self.direction)
        
        # Draw white die with black border
        pygame.draw.rect(screen, (255, 255, 255), (x, y, size, size))
        pygame.draw.rect(screen, (0, 0, 0), (x, y, size, size), 2)
        
        # If die has been rolled, draw the dots
        if self.value is not None:
            dot_radius = size // 10
            for rel_x, rel_y in self.dot_positions[self.value]:
                # Convert relative positions to actual screen positions
                dot_x = x + int(rel_x * size)
                dot_y = y + int(rel_y * size)
                pygame.draw.circle(screen, (0, 0, 0), (dot_x, dot_y), dot_radius)