while True:
    user_name = input('Enter the Username:  ')
    name_len = len(user_name)
    if name_len <= 3:
        print('Username must have more than 3 characters')
    elif name_len > 50:
        print('Character limit reached')
    else:
        print('Username is good to go')
        break    
