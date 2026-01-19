def validate_input():
    options = ['SET', 'GET', 'UNSET', 'NUMEQUALTO', 'BEGIN', 'ROLLBACK', 'COMMIT', 'END']
    instructions = """\n
    SET – assign a value to a variable
    GET – retrieve the value of a variable
    UNSET – reset a variable to its default value
    NUMEQUALTO – check how many variables have a given value
    BEGIN – open a new transaction block
    ROLLBACK – undo all commands issued in the most recent transaction block
    COMMIT – permanently apply all changes from open transaction blocks
    END – terminate the process
    \n"""

    command = input(f"\nChoose an option: SET, GET, UNSET, NUMEQUALTO, BEGIN, ROLLBACK, COMMIT or END: {instructions}")

    split_command = command.upper().split()

    if not split_command:
        print("\nInvalid command\n")
        return None, None

    command = split_command[0]

    if command in options:
        return command, split_command

    print("\nInvalid command\n")
    return None, None


def redis():
    variables = {}  # Dicionário
    transactions = []  # Lista para adicionar os dicionários


    def access_transactions(name):
        if not transactions:
            return

        last_transaction = transactions[-1]  # índice -1 serve para buscar último valor adicionado

        if name not in last_transaction:
            last_transaction[name] = variables.get(name)


    while True:
        command, split_command = validate_input()

        if command is None:
            continue

        if command == "END":
            print(f"\nThank you for participating!\n")
            return False

        if len(split_command) > 1:
            name = split_command[1]
        else:
            name = None

        if len(split_command) > 2:
            value = split_command[2]
        else:
            value = None

        if command == "BEGIN":
            transactions.append({})  # Criação de um novo dicionário

        elif command == "ROLLBACK":
            if not transactions:
                print("\nNo transaction in progress\n")
            else:
                last_transaction = transactions.pop()

                for old_name, old_value in last_transaction.items():
                    if old_value is None:
                        variables.pop(old_name, None)
                    else:
                        variables[old_name] = old_value
            continue

        elif command == "COMMIT":
            if not transactions:
                print("\nNo transaction in progress\n")
            else:
                transactions.clear()
            continue

        elif command == "SET":
            access_transactions(name)
            variables[name] = value
            print(f"\nValue successfully assigned to variable\n")

        elif command == "GET":
            value = variables.get(name)

            if value is None:
                print(f"\nThe variable {name} has no associated value\n")
            else:
                print(f"\nThe value assigned to {name} is {value}\n")

        elif command == "UNSET":
            access_transactions(name)
            variables.pop(name, None)

        elif command == "NUMEQUALTO":
            value = name
            count_value = list(variables.values()).count(value)
            print(f"\nThere are {count_value} variables with this value\n")

        print(f"variables: {variables}")
        print(f"transactions: {transactions}")

redis()
