# Tetris Game (Python-based Terminal Version)

## Video Demo:
https://youtu.be/woAd1RzcqSY

## Description:
Welcome to our Tetris-inspired game! This project is a terminal-based implementation of the classic game Tetris, developed using Python and the curses library. Below, you will find a detailed explanation of the project, including its design, functionality, and features.

### Introduction
This Python-based Tetris game offers a dynamic and challenging gameplay experience. Players control falling blocks, clearing rows by aligning them correctly. With adjustable difficulty levels, unique gameplay mechanics, and a scoring system based on cleared rows, this game is designed to provide hours of entertainment and strategic depth.

### Features:
- **Dynamic Grid**: The game features a resizable grid that adapts to various terminal sizes.
- **Block Types**: Seven distinct block types, each capable of rotating into multiple configurations.
- **Scoring System**: Points are awarded for clearing rows, with higher points for clearing multiple rows at once.
- **Hold Mechanism**: Allows players to save one block for strategic use later.
- **Next Block Preview**: Displays the next block coming up, helping players plan ahead.
- **Level Adjustment**: Players can adjust game difficulty by selecting different starting levels, which affect the speed of falling blocks.
- **Collision Detection**: Blocks collide properly with the walls and other blocks.
- **Game Over Logic**: The game ends when new blocks cannot be placed within the grid.

### Files Included:
- **main.py**: Main script that handles the game loop, user input, and integrates other components.
- **block.py**: Defines the `Block` class, including block shapes, rotations, and behaviors.
- **tetris.py**: Implements the core logic of the Tetris game, such as the game board, score tracking, and collision detection.
- **utils.py**: Contains helper functions for actions like pausing the game, adjusting levels, and managing game states.

### Installation:
1. Ensure you have Python installed on your machine.
2. Clone the repository from the provided link.
3. Open a terminal and navigate to the project directory.
4. Run the command `python main.py` to start the game.

### Usage:
1. Launch the game in your terminal.
2. Use the following controls to play:
   - **Arrow keys**: Move left/right or soft drop (down).
   - **Spacebar**: Rotate the block.
   - **"p"**: Pause the game.
   - **"q"**: Quit the game.
   - **"/"**: Hold the current block.
   - **"."**: Swap hold block with the current one (if available).
3. Enjoy playing the game and clearing rows to score points.

### Design Choices:
- **Collision Detection**: Robust logic ensures that blocks do not overlap or move out of bounds.
- **Block Generation**: Randomized block generation ensures each game is unique.
- **Hold Mechanism**: Adds depth to gameplay by allowing players to plan their moves strategically.
- **Terminal Adaptability**: The game adjusts to different terminal sizes, offering a dynamic gameplay experience.

### Challenges Faced:
- **Collision Logic**: Accurately detecting block positions and ensuring no overlap during rotations and movements required extensive testing.
- **Terminal Size Constraints**: Making the game adaptable to different terminal sizes and providing appropriate feedback for resizing the window was a challenge.
- **Game Over Handling**: Ensuring that blocks don't spawn in invalid positions required careful logic for new block placement.

### Future Enhancements:
- Add animations for smoother block drops.
- Introduce multiplayer functionality for cooperative or competitive play.
- Implement power-ups or special blocks to add variety to gameplay.
- Expand the scoring system with combos or bonuses for more strategic depth.

### Acknowledgments:
- **Python**: The programming language used to implement the game logic.
- **Curses Library**: A Python library used to manage terminal-based interfaces, making this game possible in a terminal environment.
