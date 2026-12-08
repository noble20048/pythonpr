list_of_cmd = ['start','stop','exit']
usr_input = input('Enter the instruction : ')
while True:
    if usr_input == list_of_cmd[0]:
        print('The car started,here we goooo!!')
    elif usr_input == list_of_cmd[1]:
        print('Oh,the car now came to a stop')
    elif usr_input == list_of_cmd[2]:
        print('Exiting the Car')
        break
    else:
        print('I dont understand this command')
    usr_input = input('Enter the instruction : ')
print("Game over")
   
    

