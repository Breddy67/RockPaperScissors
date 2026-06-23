#!/usr/bin/env python3
"""Entry point for the Rock-Paper-Scissors game."""
from src.cli import CLI


def main():
    """Run the game."""
    cli = CLI()
    cli.run()


if __name__ == "__main__":
    main() 
