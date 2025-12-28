def local_chai():
    yield "sadadsas"
    yield "adsads"

def imported_chai():
    yield "dfdafdf"
    yield "asdasds"

def full_menu():
    yield from local_chai()
    yield from imported_chai()

for chai in full_menu():
    print(chai)

def chai_stall():
    try:
        while True:
            order = yield "wating for order"
    except:
        print("stall closed,no more chai")

stall = chai_stall()
print(next(stall))
stall.close