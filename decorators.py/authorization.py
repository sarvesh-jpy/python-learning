from functools import wraps

def require_admin(func):
   @wraps(func)
   def wrapper(user_role):
      if user_role != "admin":
         print("access denail")
         return None
      else:
         return func(user_role)
   return wrapper
   
@require_admin
def acsee_tea_inventory(role):
   print("sdfakjfbjkabdjkfa")

acsee_tea_inventory("role")
acsee_tea_inventory("admin")
    