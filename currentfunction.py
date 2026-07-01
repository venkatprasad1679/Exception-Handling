def current():
    print('current function started')
    
    try:
        print(9/0)

    except Exception as e:
        print(e)
    print('current function ended')


def caller():
    print('caller start')
    current()
    print('caller ended')


print('main started')
caller()
print('main ended')
              
