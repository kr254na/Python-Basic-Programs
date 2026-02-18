numbers=list(range(1,11))
l=list(filter(lambda x:x in [n**2 for n in range(1,11)],map(lambda x:x**2,numbers)))
print(l)
