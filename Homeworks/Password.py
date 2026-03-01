

class Password_Manager:
    def __init__(self):
        self.__password = None

    def set_password(self, password):
        if len(password) > 8:
            self.__password = password
        else:
            print("Пароль должен содержать больше 8 символов.")

    def get_password(self):
        if self.__password is not None:
            return self.__password
        else:
            print("Пароль не установлен.")
            return None

    def check_password(self, password):
        if self.__password is None:
            print("Пароль не установлен.")
            return False
        return self.__password == password

manager = Password_Manager()

manager.set_password("aman_python10")

print(manager.get_password())

print(manager.check_password("aman_python10"))
print(manager.check_password("wrongpassword"))