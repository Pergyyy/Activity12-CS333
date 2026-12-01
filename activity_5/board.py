class Board:
    def __init__(self):
        self.cells = [" "] * 9

    def emptyBoard(self):
        self.cells = [" "] * 9

    def make_move(self, pos, symbol):
        if self.cells[pos-1] == " ":
            self.cells[pos-1] = symbol
            return True
        else:
            return False

    def check_winner(self):
 
        # check rows
        if self.cells[0] == self.cells[1] == self.cells[2] and self.cells[0] != " ":
            return self.cells[0]
        
        if self.cells[3] == self.cells[4] == self.cells[5] and self.cells[3] != " ":
            return self.cells[3]
        
        if self.cells[6] == self.cells[7] == self.cells[8] and self.cells[6] != " ":
            return self.cells[6]

        # check columns
        if self.cells[0] == self.cells[3] == self.cells[6] and self.cells[0] != " ":
            return self.cells[0]
        
        if self.cells[1] == self.cells[4] == self.cells[7] and self.cells[1] != " ":
            return self.cells[1]
        
        if self.cells[2] == self.cells[5] == self.cells[8] and self.cells[2] != " ":
            return self.cells[2]

        # check diagonals
        if self.cells[0] == self.cells[4] == self.cells[8] and self.cells[0] != " " or self.cells[2] == self.cells[4] == self.cells[6] and self.cells[2] != " ":
            return self.cells[4]

        return None

    # new requirement stub
    def check_tie(self):
        return None