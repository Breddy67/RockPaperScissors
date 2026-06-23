"""Unit tests for the Rock-Paper-Scissors game."""
import pytest
from src.game import Move, Game


class TestMove:
    """Tests for the Move enum."""
    
    def test_get_winner_player1(self):
        """Test that player1 wins correctly."""
        assert Move.get_winner(Move.ROCK, Move.SCISSORS) == "player1"
        assert Move.get_winner(Move.PAPER, Move.ROCK) == "player1"
        assert Move.get_winner(Move.SCISSORS, Move.PAPER) == "player1"
    
    def test_get_winner_player2(self):
        """Test that player2 wins correctly."""
        assert Move.get_winner(Move.SCISSORS, Move.ROCK) == "player2"
        assert Move.get_winner(Move.ROCK, Move.PAPER) == "player2"
        assert Move.get_winner(Move.PAPER, Move.SCISSORS) == "player2"
    
    def test_get_winner_tie(self):
        """Test that ties return None."""
        assert Move.get_winner(Move.ROCK, Move.ROCK) is None
        assert Move.get_winner(Move.PAPER, Move.PAPER) is None
        assert Move.get_winner(Move.SCISSORS, Move.SCISSORS) is None
    
    def test_from_string(self):
        """Test string conversion."""
        assert Move.from_string("rock") == Move.ROCK
        assert Move.from_string("r") == Move.ROCK
        assert Move.from_string("paper") == Move.PAPER
        assert Move.from_string("p") == Move.PAPER
        assert Move.from_string("scissors") == Move.SCISSORS
        assert Move.from_string("s") == Move.SCISSORS
        assert Move.from_string("invalid") is None


class TestGame:
    """Tests for the Game class."""
    
    def test_init_invalid_best_of(self):
        """Test that even numbers are rejected."""
        with pytest.raises(ValueError):
            Game(best_of=2)
    
    def test_play_round(self):
        """Test playing a single round."""
        game = Game(best_of=3)
        result, p_move, c_move = game.play_round(Move.ROCK)
        
        assert game.rounds_played == 1
        assert len(game.history) == 1
        assert isinstance(result, str)
        assert p_move == Move.ROCK
        assert c_move in Move
    
    def test_game_finishes_early(self):
        """Test that game ends when someone reaches rounds_to_win."""
        game = Game(best_of=3)  # Need 2 wins
        
        # Player wins first round
        game.player_score = 1
        assert not game.is_finished()
        
        # Player wins second round
        game.player_score = 2
        assert game.is_finished()
    
    def test_get_winner(self):
        """Test that overall winner is correct."""
        game = Game(best_of=3)
        game.player_score = 2
        game.computer_score = 0
        assert game.get_winner() == "Player"
        
        game = Game(best_of=3)
        game.player_score = 0
        game.computer_score = 2
        assert game.get_winner() == "Computer"
        
        game = Game(best_of=3)  # Not finished
        assert game.get_winner() is None 
