# the code contains errors also final block will be executed

print('start')
try:
    print(10/0)
except Exception as e:
    print(e)

finally:
    print('block ended')
print('ended')

    
# the code contains with out any errors also final block will be executed

print('start')
try:
    print(10/2)
except Exception as e:
    print(e)

else:
    print('no error')

finally:
    print('block ended')
print('ended')
    
 
