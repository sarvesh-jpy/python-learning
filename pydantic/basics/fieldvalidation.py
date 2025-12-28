from pydantic import BaseModel, field_validator,model_validator


class user(BaseModel):
    usernsme : str

    @field_validator('userrname')
    def usernsme_lendth(cls,v):
        if len(v) < 4:
            raise ValueError("username must 4 charaters")
        
        return v
    

class signupdata(BaseModel):
    password : str
    confirm_password : str

    @model_validator(mode = 'after')
    def password_match(cls,values):
        if values.password != values.confirmpassword:
            raise ValueError("password do not match")
        return values
