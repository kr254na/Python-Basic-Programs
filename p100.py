import random
s=""
for i in range(5):
    s+=random.choice([chr(random.randrange(97,123)),chr(random.randrange(65,91))])
print("Random string:",s)
