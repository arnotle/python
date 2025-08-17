import random

class SimpleAgent:
    def __init__(self, name):
        self.name = name
    
    def perceive(self, environment):
        # รับ input
        return random.choice(environment)
    
    def act(self, action):
        print(f"{self.name} decides to {action}")

# Environment ตัวอย่าง
env = ["eat", "sleep", "explore"]

agent = SimpleAgent("Bot")
action = agent.perceive(env)
agent.act(action)
