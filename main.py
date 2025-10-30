from account import Account, InvalidAmountError, InsufficientFundsError, AccountNotFoundError
from bank import ProfileManager

bank = ProfileManager("bank.json")

while True:
    print('''\n1. Создать счёт
2. Пополнить счёт
3. Снять деньги
4. Перевести между счетами
5. Показать все счета
6. Выйти''')

    try:
        choice = int(input('Введите номер действия: '))
    except ValueError:
        print("Введите число от 1 до 6!")
        continue

    if choice == 1:
        bank.create_account()

    elif choice == 2:
        bank.deposit_to_account()

    elif choice == 3:
        bank.withdraw_from_account()

    elif choice == 4:
        try:
            sender = input('Введите имя отправителя: ')
            receiver = input('Введите имя получателя: ')
            amount = float(input('Введите сумму перевода: '))
            bank.transfer(sender, receiver, amount)
        except AccountNotFoundError as e:
            print('Ошибка:', e)

    elif choice == 5:
        bank.show_all_accounts()

    elif choice == 6:
        print('Вы вышли из программы!')
        break
