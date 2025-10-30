import json
from pathlib import Path
from account import Account, InvalidAmountError, InsufficientFundsError, AccountNotFoundError

out_path = Path("bank.json")

class ProfileManager:
    def __init__(self, file_path):
        self.file_path = Path(file_path)
        self.__profiles = []
        
    def create_account(self):
        try:
            if self.file_path.exists():
                with open(self.file_path, 'r', encoding='utf-8') as f:
                    self.__profiles = json.load(f)
            else:
                self.__profiles = []
            
            print("Пользователи успешно считаны!\n")
            for profile in self.__profiles:
                print(f"Имя: {profile['owner']}, Баланс: {profile['balance']}")
        
        except (FileNotFoundError, json.JSONDecodeError):
            print("Ошибка: файл не найден или повреждён!")
            self.__profiles = []  
            
        name = input('Enter your name: ')
        account_number = input('Enter your account number: ')
        balance = float(input('Enter start balance: '))
        
        new_profile = {
            "owner": name,
            "balance": balance,
            "account_number": account_number
        }
        
        self.__profiles.append(new_profile)
        
        with open(self.file_path, 'w', encoding='utf-8') as f:
            json.dump(self.__profiles, f, indent=4, ensure_ascii=False)
            
        print(f"\nПользователь {name} успешно добавлен!")
        
    def find_account(self):
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                profiles = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            print("❌ Файл не найден или повреждён!")
            return
        
        search_name = input('Введите имя: ')
        
        found = None
        for profile in profiles:
            if profile['owner'].lower() == search_name.lower():
                found = profile
                break
            
        if found:
            print("\n✅ Пользователь найден:")
            print("Имя:", found["owner"])
            print("Баланс:", found["balance"])
            print("Номер счёта:", found["account_number"])
        else:
            print("❌ Пользователь с таким именем не найден.")
            
    def deposit_to_account(self, deposit_account=None, amount=None):
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                profiles = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            print("❌ Файл не найден или повреждён!")
            return
        
        owner = input('Enter the name: ')
        amount = float(input('Enter deposit amount: '))

        found = None
        for profile in profiles:
            if profile['owner'].lower() == owner.lower():
                found = profile
                break

        if not found:
            print("Пользователь не найден.")
            return
        
        acc = Account(found['owner'], found['balance'], found['account_number'])
        
        try:
            acc.deposit(amount)
            found.update(acc.to_dict())
            
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump(profiles, f, indent=4, ensure_ascii=False)

            print(f"Счёт {acc.account_number} успешно пополнен!")
            
        except InvalidAmountError as e:
            print('Ошибка:', e)
            
    def withdraw_from_account(self, withdraw_account=None, amount=None):
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                profiles = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            print("❌ Файл не найден или повреждён!")
            return
        
        owner = input('Enter the name: ')
        amount = float(input('Enter withdraw amount: '))
        
        found = None
        for profile in profiles:
            if profile['owner'].lower() == owner.lower():
                found = profile
                break
            
        if not found:
            print("Пользователь не найден.")
            return
        
        acc = Account(found['owner'], found['balance'], found['account_number'])
        
        try:
            acc.withdraw(amount)
            found.update(acc.to_dict())
            
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump(profiles, f, indent=4, ensure_ascii=False)

            print(f"Счёт {acc.account_number} успешно обновлён!")
            
        except InvalidAmountError as e:
            print('Ошибка:', e)
            
    def get_account(self, owner):
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                profiles = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            print("❌ Файл не найден или пустой.")
            return None
        
        for p in profiles:
            if p['owner'].lower() == owner.lower():
                return Account(p['owner'], p['balance'], p['account_number'])
        raise AccountNotFoundError("Такого пользователя не существует!")
            
    def transfer(self, sender, receiver, amount):
        try:
            sender_account = self.get_account(sender)
            receiver_account = self.get_account(receiver)

            if sender_account is None or receiver_account is None:
                print("❌ Один из пользователей не найден!")
                return

            if sender_account.get_balance() < amount:
                raise InsufficientFundsError('Недостаточно денег для перевода!')

            sender_account.withdraw(amount)
            receiver_account.deposit(amount)

            # ✅ Сохраняем изменения
            with open(self.file_path, 'r', encoding='utf-8') as f:
                profiles = json.load(f)

            for p in profiles:
                if p['owner'] == sender_account.owner:
                    p.update(sender_account.to_dict())
                elif p['owner'] == receiver_account.owner:
                    p.update(receiver_account.to_dict())

            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump(profiles, f, indent=4, ensure_ascii=False)

            print(f"✅ Переведено {amount} от {sender} к {receiver}")
        except Exception as e:
            print('Ошибка:', e)
            
    def show_all_accounts(self):
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                profiles = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            print("❌ Файл не найден или повреждён!")
            return
        
        print("\n📋 Все пользователи:\n")
        for profile in profiles:
            print("Имя:", profile["owner"])
            print("Баланс:", profile["balance"])
            print("Номер счёта:", profile["account_number"])
            print("-" * 30)
