import tkinter as tk
import random

CELL_SIZE = 20
GRID_WIDTH = 20
GRID_HEIGHT = 20
UPDATE_MS = 120


def clamp(value, minimum, maximum):
    return max(minimum, min(maximum, value))


class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Snake Game")
        self.canvas = tk.Canvas(
            root,
            width=GRID_WIDTH * CELL_SIZE,
            height=GRID_HEIGHT * CELL_SIZE,
            bg="black",
        )
        self.canvas.pack()

        self.running = True
        self.reset_game()
        self.bind_keys()
        self.draw_board()
        self.root.after(UPDATE_MS, self.game_loop)

    def reset_game(self):
        self.snake = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
        self.direction = (1, 0)
        self.spawn_food()
        self.score = 0

    def bind_keys(self):
        self.root.bind("<Up>", lambda event: self.change_direction(0, -1))
        self.root.bind("<Down>", lambda event: self.change_direction(0, 1))
        self.root.bind("<Left>", lambda event: self.change_direction(-1, 0))
        self.root.bind("<Right>", lambda event: self.change_direction(1, 0))
        self.root.bind("<space>", lambda event: self.toggle_pause())
        self.root.bind("<r>", lambda event: self.restart())

    def change_direction(self, dx, dy):
        if (dx, dy) == (-self.direction[0], -self.direction[1]):
            return
        if dx != 0 or dy != 0:
            self.direction = (dx, dy)

    def spawn_food(self):
        empty_cells = [
            (x, y)
            for x in range(GRID_WIDTH)
            for y in range(GRID_HEIGHT)
            if (x, y) not in self.snake
        ]
        self.food = random.choice(empty_cells)

    def draw_board(self):
        self.canvas.delete("all")
        self.canvas.create_text(
            10,
            10,
            anchor="nw",
            fill="white",
            text=f"Score: {self.score}",
            font=("Arial", 12, "bold"),
        )

        for x, y in self.snake:
            self.draw_cell(x, y, "lime")

        self.draw_cell(self.food[0], self.food[1], "red")

        if not self.running:
            self.canvas.create_text(
                GRID_WIDTH * CELL_SIZE / 2,
                GRID_HEIGHT * CELL_SIZE / 2,
                fill="white",
                text="Game Over\nPress R to restart",
                font=("Arial", 18, "bold"),
                justify="center",
            )

    def draw_cell(self, x, y, color):
        x1 = x * CELL_SIZE
        y1 = y * CELL_SIZE
        x2 = x1 + CELL_SIZE
        y2 = y1 + CELL_SIZE
        self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="gray")

    def game_loop(self):
        if self.running:
            self.update_snake()
            self.draw_board()
        self.root.after(UPDATE_MS, self.game_loop)

    def update_snake(self):
        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = (
            clamp(head_x + dx, 0, GRID_WIDTH - 1),
            clamp(head_y + dy, 0, GRID_HEIGHT - 1),
        )

        if new_head in self.snake:
            self.running = False
            return

        self.snake.insert(0, new_head)

        if new_head == self.food:
            self.score += 1
            self.spawn_food()
        else:
            self.snake.pop()

        if not (0 <= new_head[0] < GRID_WIDTH and 0 <= new_head[1] < GRID_HEIGHT):
            self.running = False

    def toggle_pause(self):
        self.running = not self.running
        self.draw_board()

    def restart(self):
        self.running = True
        self.reset_game()
        self.draw_board()


def main():
    root = tk.Tk()
    game = SnakeGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()
                                                                                                                                                                      