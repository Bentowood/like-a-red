def validate_input():
    options = ['SET', 'GET', 'UNSET', 'NUMEQUALTO', 'END']
    instructions =  """
                    SET – assign a value to a variable
                    GET – retrieve the value of a variable
                    UNSET – reset a variable to its default value (NULL)
                    NUMEQUALTO – check how many variables have a given value
                    END – terminate the process \n
                    """
        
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

        if command == "END":
            print(f"Thank you for participating!\n")
            return False

        name = split_command[1]
        
        if 3 > len(split_command):
            value = None
        elif 2 > len(split_command):
            value = None
        elif 1 > len(split_command):
            value = None
        else:
            value = split_command[2]            


        if command == "SET":
            variables[name] = value
            print(f"Value successfully assigned to variable.\n")

        elif command == "GET":
            value = variables.get(name)
            print(f"The value assigned to {name} is {value}\n")

        elif command == "UNSET":
            variables.pop(name, None)

        elif command == "NUMEQUALTO":
            count_value = list(variables.values()).count(value)
            print(f"There are {count_value} variables with this value\n")
        
redis()


