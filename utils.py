def pin_check(pin):
    return pin.isdigit() and len(pin)==4

def amount_check(amt):
    try: return int(amt)>0
    except: return False

def log(message):
    with open('backend.log', 'a') as f:
        f.write(message+'\n')
