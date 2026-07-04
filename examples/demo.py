from src.model import CellularTransformer
import numpy as np
t = CellularTransformer()
print('CA step:', t.step(np.array([1, 0, 1, 1, 0])))