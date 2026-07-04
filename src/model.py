import numpy as np
class CellularTransformer:
    def step(self, states):
        # Basic Rule 90/30 dynamic simulator
        return np.roll(states, 1) ^ np.roll(states, -1)