from typing import Optional
from pydantic import BaseModel, Field

class Employee(BaseModel):
    id: int
    name: str = Field(
        ...,
        min_length=3,
        max_length=23,
        description="Employee name"
    )
    department: Optional[str] = 'general'
    salary: float = Field(
        ..., 
        ge=1000,
        le=131332,
        description="Annual salary in USD"
    )

class User(BaseModel):
    # 1. Email Regex: Checks for "text @ text . text"
    email: str = Field(
        ..., 
        pattern=r'^[\w\.-]+@[\w\.-]+\.\w+$'
    )
    
    # 2. Phone Regex: Checks for exactly 10 digits (common in India/USA)
    # Allows optional dashes like 123-456-7890
    phone: str = Field(
        ..., 
        pattern=r'^\d{3}-?\d{3}-?\d{4}$'
    )
    
    age: int = Field(..., ge=0, le=32)
    
    discount: float = Field(
        ...,
        ge=3,
        le=232,
        description="Discount percentage"
    )

# --- TESTING IT ---
try:
    # This should WORK
    valid_user = User(
        email="test@gmail.com", 
        phone="9876543210", 
        age=25, 
        discount=10
    )
    print("✅ Success:", valid_user.model_dump())

    # This should FAIL (Bad Email)
    bad_user = User(
        email="bad-email-address", 
        phone="9876543210", 
        age=25, 
        discount=10
    )
except Exception as e:
    print("\n❌ Error Caught:")
    # It will print 'String should match pattern...'
    print(e)