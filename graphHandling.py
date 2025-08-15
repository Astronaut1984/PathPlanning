import pygame as pg
# pygame was used instead of matplotlib for easier grid visualisation

class cell:
    # Draws A single cell with color and border information
    def __init__(self, x, y, thickness):
        self.x, self.y = x, y
        self.thickness = thickness
    def draw(self, sc, tile_size, color):
        rect_dimensions = [self.x, self.y, tile_size, tile_size]
        pg.draw.rect(sc, color, rect_dimensions)
        pg.draw.rect(sc, 'lightblue', rect_dimensions, self.thickness)

class grid_visualizer:
    # Draws the entire grid from The grid matrix accepted

    def __init__(self, grid, sc):
        self.grid = grid
        self.cell_status = {'open': 'white', 'obstacle': 'black', 'path_cell': 'red'}
        self.sc = sc
        self.tile_width = min(sc.get_width() // len(grid[0]), sc.get_height() // len(grid))
        
        # Grid to store the attributes of each cell
        self.cell_grid = []
        for i in range(grid.__len__()):
            for j in range(grid[0].__len__()):
                new_cell = cell(j * self.tile_width, i * self.tile_width, 2)
                color = self.cell_status['obstacle'] if grid[i][j] else self.cell_status['open']
                new_cell.draw(self.sc, self.tile_width, color)
                self.cell_grid.append(new_cell)

    def draw_path(self, path):
        #Draws the path using each cell's attributes, with start's color as blue, and end's color as purple

        for (row, col) in path:
            index = row * len(self.grid[0]) + col
            self.cell_grid[index].draw(self.sc, self.tile_width, self.cell_status['path_cell'])

        if(len(path) > 1):
            start = path[0]
            index = start[0] * len(self.grid[0]) + start[1]
            self.cell_grid[index].draw(self.sc, self.tile_width, "blue")

            end = path[len(path) - 1]
            index = end[0] * len(self.grid[0]) + end[1]
            self.cell_grid[index].draw(self.sc, self.tile_width, "purple")
            