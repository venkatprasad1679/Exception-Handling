def current():
    print('current start')
    print(9/0)
    print('current end')

def caller():
    print('caller start')    
    try:
        current()
    except Exception as e:
        print(e)
    print('caller end')

print('main start')
caller()
print('main end')
    
