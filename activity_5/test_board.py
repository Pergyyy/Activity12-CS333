import unittest 
from board import Board
from unittest.mock import patch
from io import StringIO

class TestBoard(unittest.TestCase):
    def setUp(self):
        self.board = Board()

    def testEmptyBoard(self):
        self.board.cells = ["X", "X", "X",
                            " ", " ", " ",
                            " ", " ", " "]
        self.board.emptyBoard()
        self.assertEqual(self.board.cells, [" "] * 9)
    
    def testValidMove(self):
        result = self.board.make_move(1, "X")
        self.assertEqual(self.board.cells[0], "X")
        self.assertTrue(result)

    def testRowOneWin(self):
        self.board.cells = ["X", "X", "X",
                            " ", " ", " ",
                            " ", " ", " "]
        self.assertEqual(self.board.check_winner(), "X")

    def testRowTwoWin(self):
        self.board.cells = [" ", " ", " ",
                            "X", "X", "X",
                            " ", " ", " "]
        self.assertEqual(self.board.check_winner(), "X")


    def testRowThreeWin(self):
        self.board.cells = [" ", " ", " ",
                            " ", " ", " ",
                            "X", "X", "X"]
        self.assertEqual(self.board.check_winner(), "X")

    def testColOneWin(self):
        self.board.cells = ["X", " ", " ",
                            "X", " ", " ",
                            "X", " ", " "]
        self.assertEqual(self.board.check_winner(), "X")

    def testColTwoWin(self):
        self.board.cells = [" ", "X", " ",
                            " ", "X", " ",
                            " ", "X", " "]
        self.assertEqual(self.board.check_winner(), "X")

    def testColThreeWin(self):
        self.board.cells = [" ", " ", "X",
                            " ", " ", "X",
                            " ", " ", "X"]
        self.assertEqual(self.board.check_winner(), "X")

    def testDiagOneWin(self):
        self.board.cells = ["X", " ", " ",
                            " ", "X", " ",
                            " ", " ", "X"]
        self.assertEqual(self.board.check_winner(), "X")

    def testDiagTwoWin(self):
        self.board.cells = [" ", " ", "X",
                            " ", "X", " ",
                            "X", " ", " "]
        self.assertEqual(self.board.check_winner(), "X")

    # new requirements
    def testTie(self):
        self.board.cells = ["X", "O", "X",
                            "O", "X", "O",
                            "O", "X", "O"]
        self.assertTrue(self.board.check_tie())

    def testInvalidMove(self):
        self.board.cells = ["X", " ", "X",
                            "O", " ", "O",
                            " ", "X", "O"]
        result = self.board.make_move(1, "O")
        self.assertEqual(self.board.cells[0], "X")
        self.assertFalse(result)

if __name__ == '__main__':
    unittest.main()
