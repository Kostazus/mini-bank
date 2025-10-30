class InsufficientFundsError(Exception):
    pass

class InvalidAmountError(Exception):
    pass

class AccountNotFoundError(Exception):
    pass


class Account:
    def __init__(self, owner, balance, account_number):
        self.owner = owner
        self.__balance = balance
        self.account_number = account_number

    def deposit(self, amount):
        try:
            if amount > 0:
                self.__balance += amount
                print(f'Ваш счёт пополнен на {amount}. Баланс: {self.__balance}')
            else:
                raise InvalidAmountError('Сумма должна быть положительной!')
        except Exception as e:
            print('Ошибка:', e)

    def withdraw(self, amount):
        try:
            if amount <= self.__balance:
                self.__balance -= amount
                print(f'С вашего счёта снято {amount}. Баланс: {self.__balance}')
            else:
                raise InsufficientFundsError('На вашем счёте недостаточно средств!')
        except Exception as e:
            print('Ошибка:', e)

    def get_balance(self):
        return self.__balance

    def to_dict(self):
        return {
            "owner": self.owner,
            "balance": self.__balance,
            "account_number": self.account_number
        }
