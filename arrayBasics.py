import numpy as np
a=np.array([(1,2,3),(4,6,8)])
print(a)
#a=np.ones((2,2,2),dtype=np.float16)
print(a.cumsum(axis=1))
a=np.array([1,2,3])
b=np.array([1,2,3,4])
print(np.array_equal(a,b))
