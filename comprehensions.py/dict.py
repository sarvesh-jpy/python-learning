tea_price_inr = {"masala chai" : 20,
                  "grenn tea" : 40, 
                 "lemon tea": 50 }

tea_price_inr = {tea:price / 30 for tea,price in tea_price_inr.items()}
print(tea_price_inr)