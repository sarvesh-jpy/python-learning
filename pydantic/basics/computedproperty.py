from pydantic import BaseModel, computed_field,Field


class product(BaseModel):
    price : float
    quantity:int

    @computed_field
    @property
    def total_price(self) -> float:
        return self.price * self.quantity

class booking(BaseModel):
    user_id:int
    room_id:int
    nights : int = Field(...,ge=2)
    rate_per_night:float

    @computed_field
    @property
    def total_amount(self) -> float:
        return self.nights * self.rate_per_night
    

booking = booking(
     user_id= 123,
     room_id=878,
     nights=3,
     rate_per_night=2323
)

print(booking.total_amount)
print(booking.model_dump)