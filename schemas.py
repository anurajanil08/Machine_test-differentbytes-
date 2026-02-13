from pydantic import BaseModel

class user_data(BaseModel):
  name :str
  email : str
  message : str

