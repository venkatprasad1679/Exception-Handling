class DemoError(BaseException):
    def __init__(self,msg):
        self.msg=msg

print('main starts')
try:
    raise DemoError('User error ')
except DemoError as d:
    print(d)

print('end')
