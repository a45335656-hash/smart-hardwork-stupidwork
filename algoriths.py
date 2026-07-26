n=4
print("counting the game points for n=",n)
total=n*(n+1)//2
print("formula way")
print("total points=",total)
print("number of steps needed=",1)
print()

total=0
steps=0
for i in range(1,n+1):
    total+=i
    steps+=1
print("loop way")
print("total points=",total)
print("number of steps needed=",steps)
print()

total=0
steps=0
for i in range(1,n+1):
    for j in range(1,i+1):
        total+=1
        steps+=1
print("nested loop way")
print("total points=",total)
print("number of steps needed=",steps)
print()