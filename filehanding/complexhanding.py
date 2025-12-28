def serve_chai(flavor):
    try :
        print(f"Serving {flavor} Chai.")
        if flavor == "Tulsi":
                raise ValueError("not order this again")
    except ValueError as e:
             print(KeyError(e))
    else:
            print(f"enjoy {flavor} chai")
    finally: 
         print("next customer please")

serve_chai("Masala")
serve_chai("Tulsi")
