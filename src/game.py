"""Core game logic for Rock-Paper-Scissors."""
import random
from enum import Enum
from typing import Tuple, Optional


class Move(Enum):
    """Represents the possible moves in the game."""
    ROCK = "rock"
    PAPER = "paper"
    SCISSORS = "scissors"
    
    @classmethod
    def get_winner(cls, move1: 'Move', move2: 'Move') -> Optional[str]:
        """
        Determines the winner between two moves.
        
        Returns:
            "player1" if move1 beats move2
            "player2" if move2 beats move1
            None if it's a tie
        """
        if move1 == move2:
            return None
        
        winning_combos = {
            cls.ROCK: cls.SCISSORS,
            cls.PAPER: cls.ROCK,
            cls.SCISSORS: cls.PAPER
        }
        
        if winning_combos[move1] == move2:
            return "player1"
        return "player2"
    
    @classmethod
    def get_random(cls) -> 'Move':
        """Returns a random move."""
        return random.choice(list(cls))
    
    @classmethod
    def from_string(cls, value: str) -> Optional['Move']:
        """Converts a string to a Move enum value."""
        value = value.lower().strip()
        for move in cls:
            if move.value == value or move.value.startswith(value):
                return move
        return None


class Game:
    """Manages the game state and rounds."""
    
    def __init__(self, best_of: int = 3):
        """
        Initializes a new game.
        
        Args:
            best_of: Number of rounds to win (must be odd, e.g., 3, 5, 7)
        """
        if best_of % 2 == 0:
            raise ValueError("best_of must be an odd number")
        
        self.best_of = best_of
        self.rounds_to_win = (best_of // 2) + 1
        self.player_score = 0
        self.computer_score = 0
        self.rounds_played = 0
        self.history = []  # List of (player_move, computer_move, winner)
    
    def play_round(self, player_move: Move) -> Tuple[str, Move, Move]:
        """
        Plays a single round.
        
        Args:
            player_move: The player's chosen move
            
        Returns:
            Tuple of (result_message, player_move, computer_move)
        """
        computer_move = Move.get_random()
        winner = Move.get_winner(player_move, computer_move)
        
        if winner == "player1":
            self.player_score += 1
            result = "You win this round! 🎉"
        elif winner == "player2":
            self.computer_score += 1
            result = "Computer wins this round! 🤖"
        else:
            result = "It's a tie! 🤝"
        
        self.rounds_played += 1
        self.history.append((player_move, computer_move, winner))
        
        return result, player_move, computer_move
    
    def is_finished(self) -> bool:
        """Returns True if the game is finished."""
        return (self.player_score >= self.rounds_to_win or 
                self.computer_score >= self.rounds_to_win)
    
    def get_score(self) -> str:
        """Returns the current score as a string."""
        return f"Player: {self.player_score} - Computer: {self.computer_score}"
    
    def get_winner(self) -> Optional[str]:
        """Returns the overall winner, or None if the game isn't finished."""
        if not self.is_finished():
            return None
        if self.player_score > self.computer_score:
            return "Player"
        return "Computer"