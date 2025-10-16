from random import sample
from copy import deepcopy
from selection import SelectNumber

SUB_GRID_SIZE = 3
GRID_SIZE = SUB_GRID_SIZE * SUB_GRID_SIZE


def create_line_coordinates(cell_size: int) -> list[list[tuple]]:
    points = []
    grid_length = cell_size * 9
    for y in range(1, 9):
        points.append([(0, y * cell_size), (grid_length, y * cell_size)])
    for x in range(1, 9):
        points.append([(x * cell_size, 0), (x * cell_size, grid_length)])
    return points


def is_valid_grid(grid: list[list[int]]) -> bool:
    # Check rows and columns
    for i in range(9):
        row = [num for num in grid[i] if num != 0]
        col = [grid[r][i] for r in range(9) if grid[r][i] != 0]
        if len(set(row)) != len(row) or len(set(col)) != len(col):
            return False

    # Check 3x3 boxes
    for box_y in range(0, 9, 3):
        for box_x in range(0, 9, 3):
            nums = []
            for i in range(3):
                for j in range(3):
                    val = grid[box_y + i][box_x + j]
                    if val != 0:
                        nums.append(val)
            if len(set(nums)) != len(nums):
                return False

    return True


def solve_sudoku(grid):
    for y in range(9):
        for x in range(9):
            if grid[y][x] == 0:
                for num in range(1, 10):
                    grid[y][x] = num
                    if is_valid_grid(grid) and solve_sudoku(grid):
                        return True
                    grid[y][x] = 0
                return False
    return True


def generate_complete_grid() -> list[list[int]]:
    grid = [[0 for _ in range(9)] for _ in range(9)]
    solve_sudoku(grid)
    return grid


def remove_numbers(grid: list[list[int]], level: str = "medium") -> None:
    difficulty = {
        "easy": 30,
        "medium": 40,
        "hard": 55
    }
    empties = difficulty.get(level, 40)
    count = 0
    while count < empties:
        y = sample(range(9), 1)[0]
        x = sample(range(9), 1)[0]
        if grid[y][x] != 0:
            grid[y][x] = 0
            count += 1


class Grid:
    def __init__(self, pygame, font):
        self.pygame = pygame
        self.cell_size = 90
        self.line_coordinates = create_line_coordinates(self.cell_size)
        self.win = False
        self.game_font = font
        self.grid = generate_complete_grid()
        self.__test_grid = deepcopy(self.grid)
        remove_numbers(self.grid, level="medium")
        self.occupied_cell_coordinates = self.pre_occupied_cells()
        self.selection = SelectNumber(pygame, self.game_font)
        self.selected_cell = None

    def restart(self) -> None:
        self.grid = generate_complete_grid()
        self.__test_grid = deepcopy(self.grid)
        remove_numbers(self.grid, level="medium")
        self.occupied_cell_coordinates = self.pre_occupied_cells()
        self.win = False
        self.selected_cell = None

    def check_grids(self):
        for y in range(9):
            for x in range(9):
                if self.grid[y][x] != self.__test_grid[y][x]:
                    return False
        return True

    def is_cell_preoccupied(self, x: int, y: int) -> bool:
        return (y, x) in self.occupied_cell_coordinates

    def get_mouse_click(self, x: int, y: int, selected_value=None) -> None:
        if x <= self.cell_size * 9 and y <= self.cell_size * 9:
            grid_x, grid_y = x // self.cell_size, y // self.cell_size
            if not self.is_cell_preoccupied(grid_x, grid_y):
                self.selected_cell = (grid_x, grid_y)

        self.selection.button_clicked(x, y)
        if selected_value and self.selected_cell:
            cell_x, cell_y = self.selected_cell
            if self.is_valid_move(cell_x, cell_y, selected_value):
                self.set_cell(cell_x, cell_y, selected_value)
                if self.check_grids():
                    print("Won, Game Over!")
                    self.win = True

    def handle_key_input(self, key: int) -> None:
        if self.selected_cell and self.pygame.K_1 <= key <= self.pygame.K_9:
            value = key - self.pygame.K_0
            x, y = self.selected_cell
            if self.is_valid_move(x, y, value):
                self.set_cell(x, y, value)
                if self.check_grids():
                    print("Won, Game Over!")
                    self.win = True

    def is_valid_move(self, x: int, y: int, value: int) -> bool:
        for i in range(9):
            if self.grid[y][i] == value:
                return False
            if self.grid[i][x] == value:
                return False

        start_row = (y // 3) * 3
        start_col = (x // 3) * 3
        for i in range(3):
            for j in range(3):
                if self.grid[start_row + i][start_col + j] == value:
                    return False

        return True

    def pre_occupied_cells(self) -> list[tuple]:
        return [(y, x) for y in range(9) for x in range(9) if self.get_cell(x, y) != 0]

    def __draw_lines(self, pg, surface) -> None:
        for index, point in enumerate(self.line_coordinates):
            color = (0, 0, 0) if index in [2, 5, 10, 13] else (230, 230, 230)
            pg.draw.line(surface, color, point[0], point[1])

    def __draw_numbers(self, surface) -> None:
        for y in range(9):
            for x in range(9):
                value = self.get_cell(x, y)
                if value != 0:
                    color = (0, 200, 255) if (y, x) in self.occupied_cell_coordinates else (0, 255, 0)
                    text_surface = self.game_font.render(str(value), True, color)
                    text_rect = text_surface.get_rect(center=(x * self.cell_size + self.cell_size // 2,
                                                              y * self.cell_size + self.cell_size // 2))
                    surface.blit(text_surface, text_rect)

    def draw_all(self, pg, surface):
        self.__draw_lines(pg, surface)
        self.__draw_numbers(surface)
        if self.selected_cell:
            x, y = self.selected_cell
            rect = pg.Rect(x * self.cell_size, y * self.cell_size, self.cell_size, self.cell_size)
            pg.draw.rect(surface, (255, 200, 200), rect, 3)
        self.selection.draw(pg, surface)

    def get_cell(self, x: int, y: int) -> int:
        return self.grid[y][x]

    def set_cell(self, x: int, y: int, value: int) -> None:
        self.grid[y][x] = value

    def show(self):
        for row in self.grid:
            print(row)
