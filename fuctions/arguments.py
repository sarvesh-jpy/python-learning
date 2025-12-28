chai = [1,2,3]

def edit_chai(cup) :
    cup[1] = 43
edit_chai(chai)

print(chai)


def make_cahi(tea,milk,sugar):
    print(tea,milk,sugar)

make_cahi("sdasd","asdasd","asdasjbj")
make_cahi(tea="dsasd",milk="sda",sugar="no")


def special_chai(*args,**kwargs):

    print("ingredients",args)
    print("extras", kwargs)
special_chai("cinnaon", "globall", sfasfsf = "money", foam = "fasfsf")

def chai_order(order= None):
    if order in None :
        order = []

chai_order()


