import matplotlib.pyplot as plt
import numpy as np
x1=[1,2,3,4,6]
y1=[10,100,400,200,300]
plt.plot(x1,y1,'#f00',label='Line 1',marker='o',markeredgecolor='b')
x2=[3,5,7,9]
y2=[102,0,500,305]
plt.text(3,102,'k')
plt.plot(x2,y2,'#000',label='Line 2',marker='d',markeredgecolor='white')
plt.title("Two lines on graph")
plt.legend()
plt.xlabel('x axis')
plt.ylabel('y axis')
plt.show()
x3=['1-10','11-20','21-30','31-40']
y3=[100,200,300,400]
plt.bar(x3,y3,color=['r','b','g','y'])
plt.xlabel('Overs')
plt.ylabel('Runs')
plt.title('Match')
plt.show()
slices=[5,20,100,30,60]
dept=['Sales','HR','Finance','Production','Account']
colors=['r','g','b','y','#ff0']
plt.pie(slices,labels=dept,colors=colors,explode=[0,1,0,0,0],shadow=True,autopct="%.1f%%")
plt.legend(loc='best')
plt.show()
