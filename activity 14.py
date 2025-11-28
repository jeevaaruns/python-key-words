def multiply(a,b):
    return(a*b)

product=multiply(5,10)
print('answer',product)

for i in range(11):
    if i==5:
        continue
    print(i)

for i in range(11):
    if i==5:
        break
    print(i)

a = input('enter a word : ')
for i in a:
    if i=='A':
        print('A is found')
        break
    else:
        print('A is not found')


for i in range(16):
    if i%10==0:
        print('joy')
    elif i%5==0:
        print('fun')
    elif i%3==0:
        print('cute')
    elif i%9==0:
        print('cat')
    else:
        print(i)

num=int(input('num= '))
while num>0:
    num=num-1
    if num==5:
        continue
    print('num= ',num)


