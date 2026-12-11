import numpy as np

rng = np.random.default_rng() #initialize the random num generator

arr_int = rng.integers(low=1, high=100, endpoint=True) 

"""
Notes for myself here. low is inclusive while high isnt. So adding endpoint=True makes the high inclusive too. 
Or you can just make high += 1 , but that didnt amaze me much :)
"""

