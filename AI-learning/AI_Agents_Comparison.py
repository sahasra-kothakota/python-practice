"""
Three different AI agents with different abilities.
See how each one is different!
"""

# ============================================
# AGENT #1: SIMPLE AGENT (Dumb)
# ============================================
class SimpleAgent:
    """Does the same thing every time - NO LEARNING"""

    def __init__(self, name):
        self.name = name

    def see(self, your_move):
        """See what you played"""
        print(f"  {self.name} sees: {your_move}")

    def think(self):
        """Think (not really - just picks randomly)"""
        return "rock"

    def act(self, your_move):
        """Act - play the same move always"""
        self.see(your_move)
        my_move = self.think()
        return my_move


# ============================================
# AGENT #2: LEARNING AGENT (Smarter)
# ============================================
class LearningAgent:
    """Learns from your moves and adapts"""

    def __init__(self, name):
        self.name = name
        self.memory = []  # REMEMBERS your moves!

    def see(self, your_move):
        """See and REMEMBER what you played"""
        self.memory.append(your_move)
        print(f"  {self.name} sees: {your_move}")
        print(f"  {self.name} remembers: {self.memory}")

    def think(self):
        """Think - look for patterns in your moves"""
        if len(self.memory) > 2:
            # What do you play most?
            your_favorite = max(set(self.memory), key=self.memory.count)
            print(f"  {self.name} thinks: 'You like playing {your_favorite}!'")

            # Play the winning move!
            if your_favorite == "rock":
                return "paper"
            elif your_favorite == "paper":
                return "scissors"
            else:
                return "rock"
        return "rock"

    def act(self, your_move):
        """Act - play smart based on what you learned"""
        self.see(your_move)
        my_move = self.think()
        return my_move


# ============================================
# AGENT #3: GOAL-SEEKING AGENT (Smartest)
# ============================================
class GoalAgent:
    """Has a goal and uses memory + strategy to reach it"""

    def __init__(self, name, goal):
        self.name = name
        self.goal = goal  # The goal: "win 3 games"
        self.memory = []
        self.wins = 0

    def see(self, your_move):
        """See your move and check progress toward goal"""
        self.memory.append(your_move)
        print(f"  {self.name} sees: {your_move}")
        print(f"  {self.name}'s goal: {self.goal} (Progress: {self.wins} wins)")

    def think(self):
        """Think - strategy to reach the goal"""
        if len(self.memory) > 1:
            your_favorite = max(set(self.memory), key=self.memory.count)
            print(f"  {self.name} thinks: 'I need to win! You play {your_favorite}, so I'll play the counter!'")

            # Counter your move
            if your_favorite == "rock":
                return "paper"
            elif your_favorite == "paper":
                return "scissors"
            else:
                return "rock"
        return "rock"

    def act(self, your_move):
        """Act - decide move AND track if goal is reached"""
        self.see(your_move)
        my_move = self.think()

        # Check if I won
        if (my_move == "rock" and your_move == "scissors") or \
           (my_move == "paper" and your_move == "rock") or \
           (my_move == "scissors" and your_move == "paper"):
            self.wins += 1
            print(f"  🎉 {self.name} WON! (Goal progress: {self.wins}/3)")

        return my_move


# ============================================
# COMPARE ALL THREE AGENTS
# ============================================
print("=" * 60)
print("COMPARING 3 DIFFERENT AI AGENTS")
print("=" * 60)

agent1 = SimpleAgent("Dumb Bot")
agent2 = LearningAgent("Smart Bot")
agent3 = GoalAgent("Super Smart Bot", "win 3 games")

# Play one round with each
print("\n🎮 ROUND 1: Player plays ROCK\n")

print("Agent #1 (Simple):")
move1 = agent1.act("rock")
print(f"  Result: {move1}\n")

print("Agent #2 (Learning):")
move2 = agent2.act("rock")
print(f"  Result: {move2}\n")

print("Agent #3 (Goal-Seeking):")
move3 = agent3.act("rock")
print(f"  Result: {move3}\n")

print("=" * 60)
print("🎮 ROUND 2: Player plays ROCK AGAIN\n")

print("Agent #1 (Simple):")
move1 = agent1.act("rock")
print(f"  Result: {move1}\n")

print("Agent #2 (Learning):")
move2 = agent2.act("rock")
print(f"  Result: {move2}\n")

print("Agent #3 (Goal-Seeking):")
move3 = agent3.act("rock")
print(f"  Result: {move3}\n")

print("=" * 60)
print("\n📊 THE DIFFERENCES:\n")
print("Agent #1 (SIMPLE):")
print("  ❌ Plays the same move every time")
print("  ❌ Doesn't remember anything")
print("  ❌ Never gets better\n")

print("Agent #2 (LEARNING):")
print("  ✅ Remembers what you played")
print("  ✅ Finds patterns in your moves")
print("  ✅ Adapts based on what it learned\n")

print("Agent #3 (GOAL-SEEKING):")
print("  ✅ Remembers everything")
print("  ✅ Has a specific GOAL")
print("  ✅ Tracks progress toward the goal")
print("  ✅ Uses strategy to reach the goal\n")
