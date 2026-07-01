print('start')

try:
    print(10/0)
except Exception as e:
    print(e)


try:
    print(x)
except Exception as e:
    print(e)


try:
    l=[1]
    print(l[2])
except Exception as e:
    print(e)


print('end')
    
    
