
import pygame
from cell import Cell
from sudoku_generator import generate_sudoku


class Board:
    def __init__(self, width, height, screen, difficulty):
        self.width = width
        self.height = height
        self.screen = screen
        self.difficulty = difficulty
        self.selected = None

        levels = {
            "easy": 30,
            "medium": 40,
            "hard": 50
        }

        removed = levels[difficulty.lower()]
        self.board = generate_sudoku(9, removed)
        self.original_board = [
            row[:] for row in self.board
        ]

        self.cells = [
            [
                Cell(self.board[r][c], r, c, screen)
                for c in range(9)
            ]
            for r in range(9)
        ]

        for row in self.cells:
            for cell in row:
                cell.width = width // 9
                cell.height = height // 9

    def draw(self):
        for row in self.cells:
            for cell in row:
                cell.draw()

        for i in range(10):
            thickness = 4 if i % 3 == 0 else 1

            pygame.draw.line(
                self.screen,
                (0, 0, 0),
                (0, i * self.height // 9),
                (self.width, i * self.height // 9),
                thickness
            )

            pygame.draw.line(
                self.screen,
                (0, 0, 0),
                (i * self.width // 9, 0),
                (i * self.width // 9, self.height),
                thickness
            )

    def select(self, row, col):
        if 0 <= row < 9 and 0 <= col < 9:
            for cells_row in self.cells:
                for cell in cells_row:
                    cell.selected = False

            self.cells[row][col].selected = True
            self.selected = (row, col)

    def click(self, x, y):
        if 0 <= x < self.width and 0 <= y < self.height:
            row = y * 9 // self.height
            col = x * 9 // self.width
            return row, col

        return None

    def clear(self):
        if self.selected is not None:
            row, col = self.selected
            cell = self.cells[row][col]

            if cell.original == 0 and cell.value == 0:
                cell.set_sketched_value(0)

    def sketch(self, value):
        if self.selected is not None:
            row, col = self.selected
            cell = self.cells[row][col]

            if cell.original == 0 and cell.value == 0:
                if 1 <= value <= 9:
                    cell.set_sketched_value(value)

    def place_number(self, value):
        if self.selected is not None:
            row, col = self.selected
            cell = self.cells[row][col]

            if cell.original == 0 and cell.value == 0:
                if 1 <= value <= 9:
                    cell.set_cell_value(value)
                    cell.set_sketched_value(0)
                    self.update_board()

    def reset_to_original(self):
        for row in range(9):
            for col in range(9):
                self.cells[row][col].set_cell_value(
                    self.original_board[row][col]
                )
                self.cells[row][col].set_sketched_value(0)

        self.update_board()

    def is_full(self):
        return all(
            cell.value != 0
            for row in self.cells
            for cell in row
        )

    def update_board(self):
        self.board = [
            [cell.value for cell in row]
            for row in self.cells
        ]

    def find_empty(self):
        self.update_board()

        for row in range(9):
            for col in range(9):
                if self.board[row][col] == 0:
                    return row, col

        return None

    def check_board(self):
        self.update_board()
        required = set(range(1, 10))

        for row in self.board:
            if set(row) != required:
                return False

        for col in range(9):
            values = {
                self.board[row][col]
                for row in range(9)
            }

            if values != required:
                return False

        for r in range(0, 9, 3):
            for c in range(0, 9, 3):
                values = {
                    self.board[row][col]
                    for row in range(r, r + 3)
                    for col in range(c, c + 3)
                }

                if values != required:
                    return False

        return True
