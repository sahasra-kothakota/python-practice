import random

class SimpleAgent:
    """A simple AI agent that learns to play rock-paper-scissors"""

    def __init__(self, name):
        self.name = name
        self.choices = ["rock", "paper", "scissors"]
        self.memory = []  # Remember what the opponent played
        self.wins = 0
        self.losses = 0
        self.ties = 0

    def see_opponent_move(self, move):
        """The agent SEES what the opponent did"""
        self.memory.append(move)

    def think(self):
        """The agent THINKS about what to play"""
        # If we have memory, try to predict what opponent will do
        if len(self.memory) > 2:
            # Look at the last few moves
            recent_moves = self.memory[-3:]
            most_common = max(set(recent_moves), key=recent_moves.count)

            # Play the winning move against their pattern
            if most_common == "rock":
                return "paper"
            elif most_common == "paper":
                return "scissors"
            else:
                return "rock"

        # If no pattern yet, play randomly
        return random.choice(self.choices)

    def play(self, opponent_move):
        """The agent ACTS - makes a move and judges the result"""
        # First, see what opponent did
        self.see_opponent_move(opponent_move)

        # Then, think about what to play
        my_move = self.think()

        # Check who won
        if my_move == opponent_move:
            result = "tie"
            self.ties += 1
        elif (my_move == "rock" and opponent_move == "scissors") or \
             (my_move == "paper" and opponent_move == "rock") or \
             (my_move == "scissors" and opponent_move == "paper"):
            result = "win"
            self.wins += 1
        else:
            result = "loss"
            self.losses += 1

        return my_move, result

    def show_stats(self):
        """Show how the agent is doing"""
        print(f"\n{self.name}'s Stats:")
        print(f"  Wins: {self.wins}")
        print(f"  Losses: {self.losses}")
        print(f"  Ties: {self.ties}")
        print(f"  Memory of opponent moves: {self.memory}")


# Let's create an AI agent and play!
print("🤖 Welcome to AI Agent: Rock-Paper-Scissors!")
print("=" * 100)

agent = SimpleAgent(input("What do you wanna call me?\n").title())
rounds = 0
max_rounds = 5

print(f"\nPlaying {max_rounds} rounds against {agent.name}...\n")

while rounds < max_rounds:
    rounds += 1
    print(f"Round {rounds}:")

    # Get player's move
    while True:
        player_move = input("  Your move (rock/paper/scissors): ").lower()
        if player_move in ["rock", "paper", "scissors"]:
            break
        print("  Invalid move! Try again.")

    # Agent plays
    agent_move, result = agent.play(player_move)
    print(f"  Agent plays: {agent_move}")
    print(f"  Result: {result.upper()}!")
    print()

# Show final stats
agent.show_stats()
print(f"\n🎮 Game Over! {agent.name} learned from your patterns!")
