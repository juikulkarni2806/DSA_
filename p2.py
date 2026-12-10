n=int(input("Enter Your Number:"))
pos=int(input("Enter Your Position:"))
bit=int(input("Enter Bit:"))
if(bit==1):
    n=n|(1<<pos)
    print(n)
elif(bit==0):
    n=n&(~(1<<pos))
    print(n)
else:
    print("Invalid bit!")