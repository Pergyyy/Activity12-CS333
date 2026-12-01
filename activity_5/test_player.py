import unittest
from player import Player
from unittest.mock import patch

class TestPlayer(unittest.TestCase):
    def setUp(self):
        self.player = Player("X")

    def testSymbol(self):
        self.assertEqual(self.player.symbol, "X")

    def test_validate_move_in_bounds(self):
        inBoundsInput = 1
        outOfBoundsInput = 0
        self.assertTrue(self.player.validate_move(inBoundsInput))
        self.assertFalse(self.player.validate_move(outOfBoundsInput))


if __name__ == '__main__':
    unittest.main()
