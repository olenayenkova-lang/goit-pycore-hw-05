def input_error(func):
    """
    Декоратор для обробки помилок введення користувача.
    """

    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)

        except ValueError:
            return "Give me name and phone please."

        except KeyError:
            return "Contact not found."

        except IndexError:
            return "Enter the argument for the command."

    return inner


def parse_input(user_input):
    """
    Розбирає введений рядок на команду та аргументи.
    """

    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()

    return cmd, *args


@input_error
def add_contact(args, contacts):
    """
    Додає новий контакт.
    """

    name, phone = args
    contacts[name] = phone

    return "Contact added."


@input_error
def change_contact(args, contacts):
    """
    Змінює номер телефону існуючого контакту.
    """

    name, phone = args

    if name not in contacts:
        raise KeyError

    contacts[name] = phone

    return "Contact updated."


@input_error
def show_phone(args, contacts):
    """
    Показує номер телефону контакту.
    """

    name = args[0]

    if name not in contacts:
        raise KeyError

    return contacts[name]


@input_error
def show_all(contacts):
    """
    Показує всі контакти.
    """

    if not contacts:
        return "No contacts saved."

    result = []

    for name, phone in contacts.items():
        result.append(f"{name}: {phone}")

    return "\n".join(result)


def main():
    """
    Основний цикл роботи бота.
    """

    contacts = {}

    print("Welcome to the assistant bot!")

    while True:

        user_input = input("Enter a command: ").strip()

        if not user_input:
            print("Please enter a command.")
            continue

        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args, contacts))

        elif command == "change":
            print(change_contact(args, contacts))

        elif command == "phone":
            print(show_phone(args, contacts))

        elif command == "all":
            print(show_all(contacts))

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()