from typing import Callable

from auth import registration
from utils import menus


def show_auth_menu() -> Callable | None:
    """
    Show auth menu
    :return: function based on option
    """
    print(menus.auth_menu)
    option = input("Enter your option: ")
    if option == "1":
        if registration.login():
            print("Welcome to main menu")
            return show_main_menu()
        print("Username or password is incorrect")

    elif option == "2":
        if registration.register():
            print("Please login now")

    elif option == "3":
        print("Good bye")
        return None

    return show_auth_menu()


def show_main_menu() -> Callable:
    """
    Show main menu to users
    :return: function based on option
    """
    print(menus.main_menu)
    option = input("Enter your option: ")
    if option == "1":
        pass
    elif option == "2":
        pass
    elif option == "3":
        pass
    elif option == "4":
        print("Goodbye")
        return show_auth_menu()
    else:
        print("Invalid option!")

    return show_auth_menu()


if __name__ == '__main__':
    show_auth_menu()
