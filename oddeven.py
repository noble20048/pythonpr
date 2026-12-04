num = float(input('enter the num : '))
if num  == 0:
    print('zero detected')
elif num < 0:
    print('number is negative')
elif not num.is_integer():
    print("number is a decimal,can't determine") 
elif num % 2 == 0:
    print('number is even')
elif num % 2 != 0:
    print("number is odd")
  
