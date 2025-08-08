line01 = '************************'
line02 = '*                      *'
line03 = '*       Welcome!       *'


print(line01)
print(line02)
print(line03)
print(line02)
print(line01)   


for i in range(0,5):
    if i == 2:
        print(line03)
    elif i%2 !=0:
        print(line02)
    else :
        print(line01)
print("")


i = 0
while i <= 5:
    print("manish")
    i += 1
