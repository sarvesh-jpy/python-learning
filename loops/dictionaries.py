users = [
    {"id": 1, "total": 100 , "coupon": "ps200"},
    {"id": 2, "total": 200 , "coupon": "ps300"},
    {"id": 3, "total": 300 , "coupon": "ps400"},
]

discounts = {
    "ps200": 20,
    "ps300": 30,
    "ps400": 40,
}



for user in users:
    # 1. Default value (0,0) goes INSIDE the .get() parentheses
    percent, fixed = discounts.get(user["coupon"], (0, 0)) 
    
    discount = user["total"] * percent + fixed
    
    # 2. Fixed variable name in f-string and removed line break
    print(f"{user['id']} has a discount of {discount} and got discount for next visit of rupees {discount}")