a=10

try:
    assert 10=='1'
except AssertionError as a:
    print('error is an assert',a)
except Exception as e:
    print('some thing wrong')
    print(e)


        
