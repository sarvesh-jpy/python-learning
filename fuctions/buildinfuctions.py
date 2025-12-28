def chai_flavor(flavor = "masasla"):
    """return thr flavor of chai"""
    return flavor

print(chai_flavor.__doc__)
print(chai_flavor.__name__)



def generate_bill(chai=0, snacks=0):
    """Generate total bill amount
    :chai : number of chai cups(10 rupess each)
    :snacks : number of snacks(20 rupees each)
    
    :return : (totalamount, tnan)"""
    total = chai*10 + snacks*32
    return total (f"total")
    