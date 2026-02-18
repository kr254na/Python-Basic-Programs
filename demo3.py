import matplotlib.pyplot as plt
import numpy as np
x=[10,20,30,40,50]
y=[100,200,300,400,500]
y2=[80,250,340,380,520]
w=0.4
bar1=np.arange(len(x))
bar2=[i+w for i in bar1]
plt.bar(bar1,y,width=w,color='b',label='India')
plt.bar(bar2,y2,width=w,color='y',label='Australia')
plt.xticks(bar1+w/2,x)
plt.xlabel('Overs')
plt.ylabel('Runs')
plt.title('India vs Australia')
plt.legend()
plt.show()
