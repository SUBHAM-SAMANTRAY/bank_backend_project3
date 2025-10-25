class Account:
    def __init__(self, username, pin, balance=0):
        self.username = username
        self.pin = pin
        self.balance = balance

class Transaction:
    def __init__(self, typ, amount, target='', info=''):
        self.type = typ
        self.amount = amount
        self.target = target
        self.info = info
