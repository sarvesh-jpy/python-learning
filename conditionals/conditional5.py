train_sets = input("enter seat type (sleeper/ac/general/luxury): ").lower(

)

match train_sets:
    case "sleeper":
        print("price = 100")
    case "ac":
        print ("price = 200")
    case "general":
        print("price = 300")
    case "luxury":
        print("price = 500")
    case _:
        print("invalid seat type")
    