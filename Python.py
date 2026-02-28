import random

class QL:
    def __init__(self, states, actions, alpha, gamma, epsilon):
        self.states = states
        self.actions = actions
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon
        self.q_table = [[0 for _ in range(actions)] for _ in range(states)]

    def ca(self, state):
        if random.random() < self.epsilon:
            return random.randint(0, self.actions - 1)
        return max(range(self.actions), key=lambda a: self.q_table[state][a])

    def update(self, state, action, reward, next_state):
        best_next = max(self.q_table[next_state])
        self.q_table[state][action] += self.alpha * (reward + self.gamma * best_next - self.q_table[state][action])

def simulate():
    states = 10
    actions = 4
    agent = QL(states, actions, 0.1, 0.9, 0.2)
    for _ in range(1000):
        state = random.randint(0, states - 1)
        action = agent.ca(state)
        reward = random.randint(-1, 10)
        next_state = random.randint(0, states - 1)
        agent.update(state, action, reward, next_state)
    print(agent.q_table)

if __name__ == "__main__":
    simulate()