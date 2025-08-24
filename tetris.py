import curses
import time
import random
import copy

# Block class remains the same
class Block:
    # (Block logic as provided earlier)
      #Types of blocks and their coordinates
    types = [
        # I-block (Straight)
        [
            # Horizontal: @@@@
            [[1, 1], [2, 1], [3, 1], [4, 1]],
            # Vertical:
            # @
            # @
            # @
            # @
            [[1, 1], [1, 2], [1, 3], [1, 4]]
        ],

        # T-block
        [
            # Upward T:
            #  @
            # @@@
            [[2, 1], [1, 2], [2, 2], [3, 2]],
            # Rightward T:
            #  @
            #  @@
            #  @
            [[2, 1], [1, 2], [2, 2], [2, 3]],
            # Downward T:
            # @@@
            #  @
            [[1, 2], [2, 2], [3, 2], [2, 3]],
            # Leftward T:
            #  @
            # @@
            #  @
            [[2, 1], [2, 2], [3, 2], [2, 3]]
        ],

        # Square-block (O-block)
        [
            # The square block has only one configuration:
            # @@
            # @@
            [[1, 1], [2, 1], [1, 2], [2, 2]]
        ],

        # L-block
        [
            # Upward L:
            # @
            # @
            # @@
            [[1, 1], [1, 2], [1, 3], [2, 3]],
            # Rightward L:
            # @@@
            # @
            [[1, 1], [2, 1], [3, 1], [1, 2]],
            # Downward L:
            # @@
            #  @
            #  @
            [[1, 1], [2, 1], [2, 2], [2, 3]],
            # Leftward L:
            #   @
            # @@@
            [[1, 2], [2, 2], [3, 2], [3, 1]]
        ],

        # J-block (Mirrored L-block)
        [
            # Upward J:
            #  @
            #  @
            # @@
            [[2, 1], [2, 2], [2, 3], [1, 3]],
            # Rightward J:
            # @@@
            #   @
            [[1, 1], [2, 1], [3, 1], [3, 2]],
            # Downward J:
            # @@
            # @
            # @
            [[1, 1], [2, 1], [1, 2], [1, 3]],
            # Leftward J:
            # @
            # @@@
            [[1, 1], [1, 2], [2, 2], [3, 2]]
        ],

        # Z-block
        [
            # Horizontal Z:
            # @@
            #  @@
            [[1, 1], [2, 1], [2, 2], [3, 2]],
            # Vertical Z:
            #  @
            # @@
            # @
            [[2, 1], [2, 2], [1, 2], [1, 3]]
        ],

        # S-block
        [
            # Horizontal S:
            #  @@
            # @@
            [[2, 1], [3, 1], [1, 2], [2, 2]],
            # Vertical S:
            #  @
            #  @@
            #   @
            [[1, 1], [1, 2], [2, 2], [2, 3]]
        ]
    ]


    #Randomly initialize positions
    def cds_init(self):
        while(True):
            check = False
            test = copy.deepcopy(self.type)
            n = random.randint(0, 11)
            for pose in range(len(test)):
                for sq in range(len(test[pose])):
                    if test[pose][sq][0] + n > 10:
                        check = True
                        break
                    test[pose][sq][0] += n
                if check:
                    break
            if check:
                continue
            self.type = test
            self.cds = test[self.pos]
            break

    def __init__(self):
        #Set the type id randomly
        self.type_id = random.randint(0, 6)
        #Choose that type with all its info
        self.type = copy.deepcopy(self.types[self.type_id])
        #Randomly choose a pose
        self.pos = random.randint(0, len(self.type) - 1)
        #Initialize coordinates
        self.cds = self.type[self.pos]
        #Randomly initialize initial positions
        self.cds_init()
        # Set object id for comparison
        self.id = time.time()



    def __str__(self):
        return "Block"

    def __eq__(self, other):
        if isinstance(other, Block):
            return self.id == other.id
        return False


    # Moving all coordinates of the object's current type vertically by n
    def moving_vertical(self, n):
        for pose in range(len(self.type)):
            for sq in range(len(self.type[pose])):
                self.type[pose][sq][1] += n
        self.cds = self.type[self.pos]
        return True


    #Moving all coordinates of the object's current type horizontally by n
    def moving_horizontal(self, n):
        for pose in range(len(self.type)):
            for sq in range(len(self.type[pose])):
                self.type[pose][sq][0] += n
        self.cds = self.type[self.pos]
        return True


# Tetris class with modifications for curses
class Tetris:
    def __init__(self, level, stdscr):
        self.table = [
            ["#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#"],
            ["#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
            ["#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
            ["#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
            ["#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
            ["#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
            ["#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
            ["#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
            ["#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
            ["#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
            ["#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
            ["#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
            ["#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
            ["#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
            ["#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
            ["#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
            ["#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
            ["#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
            ["#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
            ["#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
            ["#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
            ["#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#"],
        ]
        self.level = level
        self.score = 0
        # The y-coordinate of the highest square
        self.highest = 20
        self.stdscr = stdscr

    def print_table(self, block=None, next=None, hold = None):
        # Get terminal dimensions
        height, width = self.stdscr.getmaxyx()

        # Game over if the blocks reach the ceiling
        if self.highest <= 0:
            return False

        # Ensure terminal is large enough
        if height < 30 or width < 16:
            self.stdscr.clear()
            self.stdscr.addstr(0, 0, "Terminal too small! Resize and try again.")
            self.stdscr.refresh()
            return "too small"

        self.stdscr.clear()

        # Print current score at the top
        self.stdscr.addstr(0, 0, f"SCORE: {self.score}")



        # Distance between score and table
        d = 8

        # Distance between score and "Next block"
        swn_d = 2

        # Distance between score and the next block
        sn_d = 3

        # Draw the game board
        for y, row in enumerate(self.table):
            for x, cell in enumerate(row):
                if y + d < height and x < width:
                    self.stdscr.addch(y + d, x, cell)

        # Draw the current block
        if block:
            for x, y in block.cds:
                if y < height and x < width:
                    if self.stdscr.inch(y + d, x) == ord('@'):
                        self.highest = 0
                    self.stdscr.addch(y + d, x, '@')

        # Draw the next block
        if next:
            for x, y in next.cds:
                if y < height and x < width:
                    self.stdscr.addch(y + sn_d, x, '@')

        # Write "Next block" above the next block
        self.stdscr.addstr(swn_d, 0, "Next block")

        # Distance between table and Hold
        h_d = 2

        # Distance between "Hold" and hold block
        hh_d = 1

        # Draw hold block
        if hold:
            for x, y in hold.types[hold.type_id][hold.pos]:
                if y < height and x < width:
                    self.stdscr.addch(y + d + hh_d, 11 + h_d + x, '@')

        self.stdscr.addstr(d, 12 + h_d, "Hold")

        self.stdscr.refresh()
        return True


    def collision(self, cds):
        for x, y in cds:
            if y >= len(self.table) or x >= len(self.table[0]) or x < 0 or y < 0:
                return True
            if self.table[y][x] in ["@", "#"]:
                return True
        return False


    # Fall down if there's a clear, print the table when done
    def fall_down(self, cleared_rows):
        # Sort the cleared rows in reverse order so that the lowest (biggest value) is first
        affected_rows = sorted(cleared_rows, reverse=True)
        # Append the current highest row reached by blocks
        affected_rows.append(self.highest)
        # Implement falling down logic
        for i in range(len(affected_rows) - 1):
            for row in sorted(range(affected_rows[i + 1] + 1, affected_rows[i] + 1), reverse=True):
                self.table[row + i] = copy.deepcopy(self.table[row - 1])
                self.table[row - 1] = ["#"] + [" "] * 10 + ["#"]
        self.highest += len(cleared_rows)  # Set the highest row accurately



    def update_table(self, cds):
        min = 22
        max = 0
        score = 0
        # The number of rows cleared
        clear = 0
        # Rows cleared
        cleared_rows = []
        i = 0
        for square in cds:
            i += 1
            if min > square[1]:
                min = square[1]
            elif max < square[1]:
                max = square[1]
            self.table[square[1]][square[0]] = "@"
        # Set the highest square reached by the blocks, return False if they reach the ceiling
        if self.highest > min:
            self.highest = min

        # Loop over all the rows reached by the now blocks to check if there's a clear
        for i in range(min, max + 1):
            if not " " in self.table[i]:
                score += 1000
                clear += 1
                cleared_rows.append(i)
                for n in range(10):
                    self.table[i][n + 1] = " "
        if score != 0:
            self.fall_down(cleared_rows)
            self.score += score * clear
        return None

    # Moving the block down, update the table and return None if it reaches the bottom. (can optionally immediately set the block at the bottom)
    def down(self, block, imd = False):
        while True:
            block.moving_vertical(1)
            if self.collision(block.cds):
                block.moving_vertical(-1)
                self.update_table(block.cds)
                return None
            if not imd:
                break
        return block

    # Moving the block horizontally by n with collision checking
    def horizontal(self, block, n):
        block.moving_horizontal(n)
        if self.collision(block.cds):
            block.moving_horizontal(n*(-1))
        return block

    # Rotate the block with collision checking
    def rotate(self, block):
        original_pos = block.pos
        block.pos += 1
        if block.pos > len(block.type) - 1:
            block.pos = 0
        block.cds = block.type[block.pos]
        if self.collision(block.cds):
            block.pos = original_pos
            block.cds = block.type[block.pos]
        return block



# Main game loop
def main(stdscr):
    curses.curs_set(0)  # Hide the cursor
    stdscr.nodelay(1)   # Make getch non-blocking

    print(welcome())
    time.sleep(2)

    game = set_level(stdscr)

    game.stdscr = stdscr  # Pass stdscr to the game instance

    current_block = Block()
    next_block = Block()
    check_block = None
    hold = None

    while True:
        stdscr.clear()

        # Draw the game board and current block
        status = game.print_table(current_block, next_block, hold)

        # Handle user input'
        key = stdscr.getch()

        # Pause or Game over
        if key == ord("p") or not status:

            # Pause
            if key == ord("p"):
                key = pause(stdscr)

                # Set status to False if press q
                if key == ord("q"):
                    status = False

            # Game over
            if not status:
                key = game_over(stdscr, game)

            # Exit the program
            if key == ord("e"):
                stdscr.clear()
                stdscr.refresh()
                print(bye())
                time.sleep(2)
                break  # Exit
            elif key == ord("a"):
                # New game
                game = Tetris(game.level, stdscr)
                game.stdscr = stdscr
                current_block = Block()
                stdscr.refresh()
                continue
            elif key == ord("l"):
                game = set_level(stdscr)
                continue
            # No need to check for ord("r") since it will continue the program as normal

        # Continue if the terminal is too small
        elif status == "too small":
                continue

        if key == curses.KEY_LEFT:
            current_block = game.horizontal(current_block, -1)
        elif key == curses.KEY_RIGHT:
            current_block = game.horizontal(current_block, 1)
        elif key == curses.KEY_DOWN:
            current_block = game.down(current_block)
        elif key == curses.KEY_UP:  # Instant drop
            current_block = game.down(current_block, imd=True)
        elif key == ord(" "):
            current_block = game.rotate(current_block)
        elif key == ord("/"):
            if check_block != current_block.id:
                # Reset current block and assign it to hold
                current_block.type = copy.deepcopy(current_block.types[current_block.type_id])
                current_block.cds = current_block.type[current_block.pos]
                hold = current_block

                # Switch current block to the next block and spam new next block
                current_block = next_block
                check_block = current_block.id
                next_block = Block()
            else:
                time.sleep(game_wait(game.level))
                current_block = game.down(current_block)

        elif key == ord("."):
            if not hold:
                time.sleep(game_wait(game.level))
                current_block = game.down(current_block)
            else:
                current_block = hold
                check_block = current_block.id
                hold = None
        # If nothing pressed
        elif key == -1:
            current_block = game.down(current_block)

        # If invalid keys pressed
        else:
            time.sleep(game_wait(game.level))
            current_block = game.down(current_block)
        # Move the block down automatically
        if not current_block:
            current_block = next_block
            next_block = Block()  # Spawn a new block if the current one is settled

        stdscr.refresh()

def game_over(stdscr, game):
    quit_game(stdscr, game)
    while True:
        key = stdscr.getch()
        if key in [ord("a"), ord("l"), ord("e")]:
            return key

def quit_game(stdscr, game):
    stdscr.clear()
    stdscr.addstr(0, 0, "GAME OVER")
    stdscr.addstr(1, 0, f"Your score: {game.score}")
    stdscr.addstr(2, 0, "Press a to restart")
    stdscr.addstr(3, 0, "Press l to reset the level")
    stdscr.addstr(4, 0, "Press e to exit")
    stdscr.refresh()

def pause(stdscr):
    stdscr.clear()
    stdscr.addstr(0, 0, "PAUSE")
    stdscr.addstr(1, 0, "Press r to resume")
    stdscr.addstr(2, 0, "Press a to restart")
    stdscr.addstr(3, 0, "Press l to reset the level")
    stdscr.addstr(4, 0, "Press q to quit the current game")
    stdscr.addstr(5, 0, "Press e to exit")
    while True:
        key = stdscr.getch()
        if key in [ord("r"), ord("a"), ord("l"), ord("e"), ord("q")]:
            return key

# Set level
def set_level(stdscr):
    stdscr.clear()
    stdscr.addstr(0, 0, "Choose a level (1 - 9): ")
    while True:
        try:
            level = int(chr(stdscr.getch()))
            break
        except ValueError:
            continue
    stdscr.timeout((10 - level) * 200) # Set a delay for the game loop (milliseconds)
    # Notify the level change
    stdscr.clear()
    stdscr.addstr(0, 0, f"Level: {level}")
    stdscr.refresh()
    time.sleep(1)
    stdscr.clear()
    return Tetris(level, stdscr)

# Wait for a fixed time according to the level
def game_wait(level):
    return int(((10 - level) * 200 * 1.1) / 1000)

def welcome():
    return "Welcome to Tetris !"

def bye():
    return "Bye ! See you later !"

if __name__ == "__main__":
    curses.wrapper(main)
