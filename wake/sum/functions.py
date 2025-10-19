import numpy as np


class A:
    
    def sum_vec(self, vec):
        return np.sum(vec)
    
class B(A):

    def sum_vec2(self, vec):
        return np.sum(vec) + 10