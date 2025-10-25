import db, models, utils

db.init_db()

def signup():
    uname = input('Username: ')
    pin = input('Set 4-digit PIN: ')
    if not utils.pin_check(pin):
        print('PIN error'); return
    try:
        db.create_user(uname, pin)
        print('Account created!')
        utils.log(f"Signup {uname}")
    except:
        print('User exists!')

def login():
    uname = input('Username: ')
    pin = input('PIN: ')
    user = db.get_user(uname)
    if not user or user[0]!=pin:
        print('Login failed')
        return None
    print('Logged in.')
    return uname

def menu(uname):
    while True:
        print('\n1.Show Balance 2.Deposit 3.Withdraw 4.Transfer 5.History 6.PIN Change 7.Logout')
        opt = input('Choose: ')
        user = db.get_user(uname)
        bal = user[1] if user else 0
        if opt=='1': print(f"Balance: Rs {bal}")
        elif opt=='2':
            amt = input('Amount:')
            if utils.amount_check(amt):
                db.update_balance(uname, int(amt))
                db.add_transaction(uname, 'Deposit', int(amt))
                print('Deposited.')
            else: print('Invalid!')
        elif opt=='3':
            amt = input('Amount:')
            if utils.amount_check(amt) and int(amt)<=bal:
                db.update_balance(uname, -int(amt))
                db.add_transaction(uname, 'Withdraw', int(amt))
                print('Withdrawn.')
            else: print('Insufficient/Invalid!')
        elif opt=='4':
            tgt = input('To username: ')
            amt = input('Amount:')
            target_user = db.get_user(tgt)
            if not target_user or tgt==uname or not utils.amount_check(amt) or int(amt)>bal:
                print('Transfer error!')
            else:
                db.update_balance(uname, -int(amt))
                db.update_balance(tgt, int(amt))
                db.add_transaction(uname, 'Transfer', int(amt), tgt)
                db.add_transaction(tgt, 'Received', int(amt), uname)
                print('Transferred.')
        elif opt=='5':
            hist = db.get_history(uname)
            for h in hist:
                print(h)
        elif opt=='6':
            old = input('Old PIN: ')
            new = input('New PIN: ')
            userpin = db.get_user(uname)[0]
            if old!=userpin or not utils.pin_check(new):
                print('PIN error!')
            else:
                db.create_user(uname, new)
                print('PIN changed.')
        elif opt=='7': break
        else: print('Invalid.')

def main():
    while True:
        print('1.Signup 2.Login 3.Exit')
        c = input('Select: ')
        if c=='1': signup()
        elif c=='2':
            user = login()
            if user: menu(user)
        elif c=='3': break
        else: print('Invalid.')
if __name__=='__main__': main()
