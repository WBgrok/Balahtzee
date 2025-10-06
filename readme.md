# Balahtzee

A dice rolling game built with Pygame, featuring smooth animations and a casino-style interface.

THIS COPY WAS WRITTEN BY

## Features

- Realistic dice rolling animation with:
  - Dynamic bouncing effects
  - Rotation simulation
  - Size pulsing for 3D feel
  - Randomized animation parameters for unique rolls
- Casino-style interface:
  - Black background
  - Dark green felt table
  - Classic white dice with black dots
- Standard D6 (six-sided) die implementation
- Responsive controls

## Requirements

- Python 3.x
- Pygame 2.5.0 or higher

## Installation

1. Clone the repository:
```powershell
git clone https://github.com/WBgrok/Balahtzee.git
cd Balahtzee
```

2. Create and activate a virtual environment:
```powershell
python -m venv venv
.\venv\Scripts\Activate
```

3. Install required packages:
```powershell
pip install -r requirements.txt
```

## How to Play

1. Run the game:
```powershell
python src/main.py
```

2. Controls:
   - Press `SPACEBAR` to roll the die
   - Close the window to exit the game

## Project Structure

```
Balahtzee/
├── src/
│   ├── main.py      # Game initialization and main loop
│   └── dice.py      # Dice class implementation
├── assets/          # Future home for game assets
├── requirements.txt # Python dependencies
└── README.md       # This file
```

## Technical Details

### Dice Animation

Each roll features randomized parameters for a unique animation:
- Bounce height: 20-40 pixels
- Bounce speed: 0.3-0.7 multiplier
- Spin amount: 3-8 pixels
- Spin speed: 0.3-0.6 multiplier
- Pulse size: 8-15 pixels
- Random initial direction (left/right)

### Display

- Window size: 800x600 pixels
- Framerate: 60 FPS
- Die size: 100x100 pixels (before animation effects)
- Classic pip patterns for numbers 1-6
