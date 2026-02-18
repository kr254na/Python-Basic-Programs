import numpy as np
from numpy import random
import matplotlib.pyplot as plt
x=random.choice(range(1,21),size=(3,3))
print(x)
y=random.choice(range(1,21),size=(3,3))
print(y)
print(np.power(x,y))
print(np.remainder(x,y))
print(np.array_equal(x,y))
'''
for i in range(3):
    for j in range(3):
        x[i,j]=int(input())
print(x)
'''
x=np.arange(0,np.pi*2,0.1)
y=np.sin(x)
z=np.cos(x)
plt.subplot(1,2,1)
plt.xticks([0,np.pi/2,np.pi,np.pi*3/2,np.pi*2])
plt.plot(x,y,label='sin x',linewidth=2,color='r',linestyle='dashdot')
plt.title('sin x graph')
plt.xlabel('angle')
plt.ylabel('sin x value')
plt.suptitle('Graphs')
plt.subplot(1,2,2)
plt.xticks([0,np.pi/2,np.pi,np.pi*3/2,np.pi*2])
plt.xlabel('angle')
plt.ylabel('cos x value')
plt.title('cos x graph')
plt.plot(x,z,label='cos x')
plt.show()
