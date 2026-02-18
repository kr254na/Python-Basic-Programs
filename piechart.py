import matplotlib.pyplot as plt
expense=[500,1400,200]
task=['Playing','Studying','Eating']
plt.pie(expense,labels=task,explode=[0,0.2,0],colors=['r','g','b'],shadow=True,startangle=180,autopct='%.1f%%')
plt.legend()
plt.title('Expenses')
plt.show()
