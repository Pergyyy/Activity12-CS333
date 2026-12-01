import unittest
from player import Player
from unittest.mock import patch

class TestPlayer(unittest.TestCase):
    def setUp(self):
        self.player = Player("X")

    def testSymbol(self):
        self.assertEqual(self.player.symbol, "X")

    