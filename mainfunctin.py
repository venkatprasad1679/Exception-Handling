def current():
    print('current function started')
    print(9/0)
    print('current function ended')


def caller():
    print('caller start')
    current()
    print('caller ended')

print('main started')

try:
    caller()
except Exception as e:
    print(e)
print('main ended')
              

