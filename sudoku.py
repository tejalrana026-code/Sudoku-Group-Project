"""Play Sudoku in a Pygame window."""

import pygame

from board import Board


SIZE = 540
HEIGHT = 630
BACKGROUND = (243, 248, 252)
INK = (20, 30, 45)
BLUE = (25, 90, 155)

ARROWS = {
    pygame.K_UP: (-1, 0),
    pygame.K_DOWN: (1, 0),
    pygame.K_LEFT: (0, -1),
    pygame.K_RIGHT: (0, 1),
}


def draw_text(screen, text, size, center, color=INK):
    label = pygame.font.Font(None, size).render(text, True, color)
    screen.blit(label, label.get_rect(center=center))


def buttons(labels, y):
    width = 148
    gap = 14
    left = (SIZE - (len(labels) * (width + gap) - gap)) // 2
    return {
        label: pygame.Rect(left + index * (width + gap), y, width, 46)
        for index, label in enumerate(labels)
    }


def handle_key(board, event):
    if event.key in ARROWS:
        if board.selected is None:
            board.select(0, 0)
            return
        row, col = board.selected
        dr, dc = ARROWS[event.key]
        board.select(row + dr, col + dc)
    elif event.key in (pygame.K_BACKSPACE, pygame.K_DELETE):
        board.clear()
    elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
        if board.selected is not None:
            row, col = board.selected
            board.place_number(board.cells[row][col].sketched_value)
    elif event.unicode in tuple("123456789"):
        board.sketch(int(event.unicode))


def main():
    pygame.init()
    try:
        screen = pygame.display.set_mode((SIZE, HEIGHT))
        pygame.display.set_caption("Sudoku")
        clock = pygame.time.Clock()
        levels = buttons(("Easy", "Medium", "Hard"), 310)
        controls = buttons(("Reset", "Restart", "Exit"), 550)
        end_controls = buttons(("Restart", "Exit"), 310)
        active_buttons = levels
        board = None
        result = None

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    action = next(
                        (name for name, rect in active_buttons.items()
                         if rect.collidepoint(event.pos)),
                        None,
                    )
                    if action in levels:
                        board = Board(SIZE, SIZE, screen, action)
                        result = None
                        active_buttons = controls
                    elif action == "Reset":
                        board.reset_to_original()
                    elif action == "Restart":
                        board = None
                        result = None
                        active_buttons = levels
                    elif action == "Exit":
                        return
                    elif board is not None and result is None:
                        cell = board.click(*event.pos)
                        if cell is not None:
                            board.select(*cell)
                if event.type == pygame.KEYDOWN and board is not None and result is None:
                    handle_key(board, event)
                    if board.is_full():
                        result = "Game Won!" if board.check_board() else "Game Over"
                        active_buttons = end_controls

            screen.fill(BACKGROUND)
            if board is None:
                draw_text(screen, "Sudoku", 80, (SIZE // 2, 218))
                draw_text(screen, "Choose a difficulty", 31, (SIZE // 2, 274))
            elif result is not None:
                draw_text(screen, result, 72, (SIZE // 2, 235))
                message = "You solved the puzzle." if result == "Game Won!" else "The completed grid has errors."
                draw_text(screen, message, 29, (SIZE // 2, 278))
            else:
                board.draw()
                draw_text(screen, "1–9 to sketch  •  Enter to place  •  Delete to clear", 24, (270, 613))

            for label, rect in active_buttons.items():
                pygame.draw.rect(screen, BLUE, rect, border_radius=8)
                draw_text(screen, label, 30, rect.center, (255, 255, 255))
            pygame.display.flip()
            clock.tick(60)
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
