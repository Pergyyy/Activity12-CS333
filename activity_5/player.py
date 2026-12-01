class Player:
    def __init__(self, symbol):
        self.symbol = symbol

    def validate_move(self, move):
        num = int(move)
        if 1 <= num <= 9:
            return True
        else:
            return False