def chai_customer():
    print("welcome to chai restaranta")
    order = yield
    while True :
        print (f"chai {order}")
        order = yield

chai = chai_customer()
next(chai)

chai.send("sdadsa")

