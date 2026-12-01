import unittest 
from board import Board
from unittest.mock import patch
from io import StringIO

class TestBoard(unittest.TestCase):
    def setUp(self):
        self.board = Board()

    def testEmptyBoard(self):
        self.assertEqual(self.board.cells, [" "] * 9)
    
    def testValidMove(self):
        result = self.board.make_move(0, "X")
        self.assertTrue(result)
        self.assertEqual(self.board.cells[0], "X")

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

    def testInvalidMove(self):
        result = self.board.make_move(11, "X")
        with self.assertRaises(IndexError):
            self.assertFalse(result)