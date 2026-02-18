d=dict.fromkeys((1,2,3,4),0)
print(d)
print(type(d.items()))
for i in d.items():
    print(i[0])
print(d.get(19,'ksjj'))
