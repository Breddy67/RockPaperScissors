"""Command-line interface for the Rock-Paper-Scissors game."""
from typing import Optional
from src.game import Game, Move


class CLI:
    """Handles user interaction via the command line."""
    
    def __init__(self):
        self.game: Optional[Game] = None
    
    def run(self):
        """Main entry point for the CLI."""
        print("\n" + "=" * 50)
        print("   🎮 ROCK-PAPER-SCISSORS CHAMPIONSHIP 🎮")
        print("=" * 50)
        
        # Setup
        best_of = self._get_rounds_config()
        self.game = Game(best_of)
        
        print(f"\nFirst to {self.game.rounds_to_win} wins! Good luck!\n")
        
        # Main game loop
        while not self.game.is_finished():
            self._display_score()
            player_move = self._get_player_move()
            
            if player_move is None:
                print("\n👋 Thanks for playing! See you next time.")
                return
            
            result, player_move, computer_move = self.game.play_round(player_move)
            self._display_round_result(result, player_move, computer_move)
        
        # Game over
        self._display_final_results()
    
    def _get_rounds_config(self) -> int:
        """Asks the user how many rounds to play."""
        while True:
            try:
                choice = input("\nBest of how many? (3, 5, or 7): ").strip()
                if choice in ["3", "5", "7"]:
                    return int(choice)
                print("❌ Please enter 3, 5, or 7.")
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                exit(0)
    
    def _get_player_move(self) -> Optional[Move]:
        """Gets the player's move from input."""
        print("\nYour move:")
        print("  [r] Rock  [p] Paper  [s] Scissors  [q] Quit")
        
        while True:
            try:
                choice = input("> ").strip().lower()
                
                if choice == 'q':
                    return None
                
                move = Move.from_string(choice)
                if move:
                    return move
                
                print("❌ Invalid input. Use r, p, s, or q.")
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                exit(0)
    
    def _display_score(self):
        """Displays the current score."""
        print("\n" + "-" * 40)
        print(f"   ROUND {self.game.rounds_played + 1}  |  {self.game.get_score()}")
        print("-" * 40)
    
    def _display_round_result(self, result: str, player_move: Move, computer_move: Move):
        """Displays the result of a single round."""
        emojis = {
            Move.ROCK: "🪨",
            Move.PAPER: "📄",
            Move.SCISSORS: "✂️"
        }
        
        print(f"\n  You: {emojis[player_move]} {player_move.value.capitalize()}")
        print(f"  Computer: {emojis[computer_move]} {computer_move.value.capitalize()}")
        print(f"\n  {result}")
        print("-" * 40)
    
    def _display_final_results(self):
        """Displays the final results of the game."""
        winner = self.game.get_winner()
        
        print("\n" + "🏆" * 20)
        print(f"   GAME OVER! {winner} WINS THE CHAMPIONSHIP! 🎉")
        print("🏆" * 20)
        print(f"\nFinal Score: {self.game.get_score()}")
        print("\nMatch History:")
        
        for i, (p_move, c_move, winner) in enumerate(self.game.history, 1):
            p_emoji = "🪨" if p_move == Move.ROCK else "📄" if p_move == Move.PAPER else "✂️"
            c_emoji = "🪨" if c_move == Move.ROCK else "📄" if c_move == Move.PAPER else "✂️"
            result = "Player ✅" if winner == "player1" else "Computer 🤖" if winner == "player2" else "Tie 🤝"
            print(f"  Round {i}: {p_emoji} vs {c_emoji} → {result}")
        
        print("\nThanks for playing! 🎮") 
