# try except block inside another try except block
a=int(input('Enter num: '))
b=int(input('Enter num: '))

try:
    print('outer block start')
    print(a)
    try:
        print('inner block started')
        print(a/b)
        print('inner block ended')
    except Exception as e:
        print(e)
    print('outer block ended')

except Exception as e:
    print(e)


    

    
