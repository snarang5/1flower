# Rotating Flower - Python Computer Graphics Project

## Overview
A Python computer graphics visualization featuring a beautiful rotating flower animation built with Pygame. The flower consists of 8 colorful petals rotating smoothly around a detailed center.

## Purpose
This project demonstrates basic computer graphics concepts including:
- Geometric shape rendering (circles, ellipses)
- Animation and rotation using trigonometry
- Color theory and visual design
- Frame rate control and smooth animation

## Current State
The application is fully functional and displays a rotating flower with:
- 8 pink and hot pink alternating petals
- Decorative center with gradient effect
- Smooth continuous rotation at 60 FPS
- Names "Pranav Sarthak and Aman" displayed above the flower
- Simple keyboard controls (ESC to quit)

## Recent Changes
- **November 18, 2025**: Initial project creation
  - Installed Python 3.11 and Pygame library
  - Created rotating flower visualization with 8 petals
  - Configured VNC workflow for graphical display
  - Added .gitignore for Python projects
  - Added custom names display above the flower

## Project Architecture

### Files
- `main.py`: Main application with Pygame rendering and animation loop
- `.gitignore`: Python-specific ignore patterns
- `pyproject.toml`: Python dependencies managed by uv
- `uv.lock`: Lock file for dependencies

### Key Components
1. **Flower Rendering** (`draw_flower` function)
   - Uses polar coordinates to position petals in a circle
   - Alternates colors for visual variety
   - Creates layered center with gradient effect

2. **Animation Loop** (`main` function)
   - 60 FPS frame rate
   - Incremental rotation angle update
   - Event handling for clean exit

3. **Configuration**
   - Window: 800x600 pixels
   - 8 petals at 50px radius each
   - 1 degree rotation per frame

## Dependencies
- Python 3.11
- Pygame 2.6.1

## How to Run
The application runs automatically via the "Run Flower" workflow, which executes `python main.py`. The flower visualization appears in VNC display.

## Controls
- **ESC key**: Exit the application
- **Window close button**: Exit the application
