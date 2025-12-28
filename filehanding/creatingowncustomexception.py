class outofindregientserror(Exception):
    pass

def make_chai(milk,sugar):
    if milk ==0 or sugar ==0:
        raise outofindregientserror ("missing some items")
    print("chai is rasdy")
    