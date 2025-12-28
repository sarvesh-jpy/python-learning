def serve_chai():
    chai_type = "Masala Chai"
    serve_chai()
    print(f"inside functions {chai_type}")

cahi_type = "Ginger Chai"
serve_chai()
print(f"outside functions {cahi_type}")
    

def chai_counter():
    cahi_order = "lemon chai"
    def take_order():
        chai_order = "masala chai"
        print(f"inside take_order {chai_order}")

chai_order = "super chai"
chai_counter()
print(f"outside chai_counter {chai_order}")

