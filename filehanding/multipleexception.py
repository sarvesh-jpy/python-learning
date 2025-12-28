menu = {"masala" : 20, "ginger" : 20}

def process_order(order , quantity):
    try :
        price = menu[order]
        cost = price * quantity
        print(f"total cost {cost}")

    except KeyError:
        print("sorry that chai is not in menu")
    except TypeError:
        print ("quantity must be in number")

process_order("masala" , 3)
process_order("quantity",3)

    

