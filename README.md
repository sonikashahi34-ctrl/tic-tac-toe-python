# Python Tic-Tac-Toe Game Engine

A functional, terminal-based Tic-Tac-Toe game built as the capstone project for the **Cisco Networking Academy (Netacad) Python Essentials 1** course. The project challenges the player to defeat an automated computer opponent using strict logic constraints.

## 🚀 Features
* **Automated Opponent:** The computer makes the first move automatically and responds dynamically to player input.
* **Coordinate Mapping:** Maps inputs 1–9 to grid coordinates using an efficient dictionary lookup.
* **Input Validation:** Prevents players from overwriting taken spaces or entering numbers outside the valid range.
* **Robust Game Loop:** Cleanly handles wins, losses, and draw scenarios without infinite loops.

## 🛠️ Concepts Applied
* Multi-dimensional lists (matrices) for board state representation.
* Tuples for static structural coordinate pairs.
* Dictionaries for efficient input-to-coordinate mapping.
* Formatted string manipulation for console UI rendering.
* Loop control structures (`while`, `break`, `continue`).

## 📋 Provided Function Specifications
The course structure required implementation of the following pre-defined function blueprints:
* `display_board(board)`: Parses and prints the board to the console.
* `enter_move(board)`: Solicits and validates user moves.
* `make_list_of_free_fields(board)`: Evaluates empty spaces on the board.
* `victory_for(board, sign)`: Evaluates rows, columns, and diagonals for win conditions.
* `draw_move(board)`: Simulates the computer's randomized movement strategy.

## 💻 How To Run
1. Ensure you have Python installed.
2. Clone this repository or download `main.py`.
3. Open your terminal and run:
   ```bash
   python main.py
   ```
