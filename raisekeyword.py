print('start')

a=int(input('enter num: '))
b=int(input('enter num: '))
try:
    if b==0:
        raise zerodivisionerror
except Exception as e:
    print(e)

print('end')
