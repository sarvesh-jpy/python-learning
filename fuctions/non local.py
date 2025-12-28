def update_order():
    chai_type = "dich"
    def kitchen():
        nonlocal chai_type
        chai_type = "sdad"
    kitchen()
    print(f"after kichtn upatw",chai_type)