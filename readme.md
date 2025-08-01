Sliding Puzzle Game 🧩
A simple 3x3 sliding puzzle game built using Python and Pygame. Rearrange the numbered tiles in order by sliding them into the empty space. Press R to reset the puzzle at any time.

🎮 Features
Classic 3x3 sliding puzzle

Shuffle on game start and reset

Win detection with a "Solved!" message

Smooth keyboard controls

🛠️ Requirements
Python 3.x

pygame library

You can install Pygame via pip:

bash
Copy
Edit
pip install pygame
▶️ How to Play
Run the game with:

bash
Copy
Edit
python sliding_puzzle.py
Controls
Key	Action
Arrow Keys	Move the tiles
R	Reset the puzzle
ESC/Close	Quit the game

Arrange the tiles in numerical order from 1 to 8 with the empty tile at the end to solve the puzzle.

🧠 Objective
Rearrange the tiles from this (random):

Copy
Edit
3 1 2
4 0 5
6 7 8
To this (goal):

Copy
Edit
1 2 3
4 5 6
7 8 0
Where 0 is the empty tile.

🖼️ Screenshot
(Include a screenshot of the game running here if desired)

📄 Code Overview
create_puzzle() – Generates a random puzzle layout.

move(puzzle, dx, dy) – Moves tiles based on input.

draw() – Renders the game window and puzzle state.

is_solved() – Checks if the puzzle is in solved order.

📘 License
MIT License – feel free to use and modify