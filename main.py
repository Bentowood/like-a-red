def validate_input():
    options = ['SET', 'GET', 'UNSET', 'NUMEQUALTO', 'END']
    instructions =  """
                    SET – assign a value to a variable
                    GET – retrieve the value of a variable
                    UNSET – reset a variable to its default value (NULL)
                    NUMEQUALTO – check how many variables have a given value
                    END – terminate the process
                    """

    while True:
        
        command = input(f"Choose an option: SET, GET, UNSET, NUMEQUALTO, or END: \n {instructions}")

        split_command = command.split()
        command = split_command[0]

        if command in options:
            return command, split_command
    
        {instructions}

def redis():
    variables = {}

    while True:
        command, split_command = validate_input()


        name = split_command[1]
        
        if 3 > len(split_command):
            value = None
        elif 2 > len(split_command):
            value = None
        else:
            value = split_command[2]            


        if command == "SET":
            # name = input(f"Variable name: ")
            # value = input(f"Value: ")

            variables[name] = value

        elif command == "GET":
            # name = input(f"Variable name: ")
            value = variables.get(name)
            print(f"The value assigned to {name} is {name} = {value}")

        elif command == "UNSET":
            # name = input(f"Variable name: ")
            variables.pop(name, None)

        elif command == "NUMEQUALTO":
            # value = input(f"Value to count: ")
            count_value = list(variables.values()).count(value)
            print(f"There are {count_value} variables with this value")

        elif command == "END":
            return False
        
redis()


