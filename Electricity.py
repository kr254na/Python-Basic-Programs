units=int(input("Enter the units of electricity consumed:"))
if units<=50:
    amt=0.5*units
elif units>50 and units<=200:
    amt=0.5*50+0.75*(units-50)
elif units>200 and units<=450:
    amt=0.5*50+0.75*150+1.2*(units-200)
else:
    amt=0.5*50+0.75*150+1.2*250+1.5*(units-450)
amt=20/100*amt+amt
print("Amount:",amt,sep="Rs")
